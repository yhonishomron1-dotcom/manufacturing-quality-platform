from pathlib import Path
import sys
from datetime import datetime
sys.path.insert(0, str(Path(__file__).parent / "src"))

import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from sqlalchemy import select
from qualityhub.database import make_session, seed_demo, Measurement, Batch
from qualityhub.spc import subgroup_statistics, xbar_r_limits, capability, CONSTANTS

st.set_page_config(page_title="Manufacturing Quality Platform", page_icon="📊", layout="wide")
st.title("📊 Manufacturing Quality Assurance Platform")
st.caption("Statistical process control and batch quality demonstrator using synthetic measurements.")
st.warning("Portfolio demonstrator only. Not a validated QMS, batch-release tool or substitute for quality-authorised review. All seeded measurements are fictional.")
session = make_session()
seed_demo(session)

page = st.sidebar.radio("Navigation", ["Overview", "SPC analysis", "Record measurement", "Batch records", "Export"])
batches = session.scalars(select(Batch)).all()

if page == "Overview":
    rows = session.scalars(select(Measurement)).all()
    st.metric("Recorded measurements", len(rows))
    st.metric("Demonstration batches", len(batches))
    st.subheader("Project capabilities")
    st.markdown("- X-bar and R charts\n- Cp/Cpk estimates with explicit assumptions\n- OOS flagging against user-entered specifications\n- Batch and measurement records\n- CSV export")
    st.info("Control limits describe process behaviour; specification limits describe requirements. They are not interchangeable.")

elif page == "SPC analysis":
    st.subheader("X-bar / R and capability analysis")
    data = session.scalars(select(Measurement).order_by(Measurement.subgroup, Measurement.id)).all()
    if not data:
        st.info("No measurements recorded.")
    else:
        batch_options = sorted({r.batch_id for r in data})
        batch_id = st.selectbox("Batch", batch_options)
        selected = [r for r in data if r.batch_id == batch_id]
        subgroup_size = st.selectbox("Subgroup size", sorted(CONSTANTS), index=3)
        vals = [r.reading for r in selected]
        usable = len(vals) - (len(vals) % subgroup_size)
        vals = vals[:usable]
        l, u = st.columns(2)
        lsl = l.number_input("Lower specification limit (LSL)", value=9.0)
        usl = u.number_input("Upper specification limit (USL)", value=11.0)
        if len(vals) >= subgroup_size:
            stats = subgroup_statistics(vals, subgroup_size)
            limits = xbar_r_limits(stats, subgroup_size)
            cap = capability(vals, lsl, usl, subgroup_size)
            c1,c2,c3,c4 = st.columns(4)
            c1.metric("Mean", f'{cap["mean"]:.4f}')
            c2.metric("Within sigma estimate", f'{cap["sigma_within"]:.4f}')
            c3.metric("Cp", f'{cap["cp"]:.3f}')
            c4.metric("Cpk", f'{cap["cpk"]:.3f}')
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=stats.subgroup, y=stats["mean"], mode="lines+markers", name="Subgroup mean"))
            for key, label in [("xbar_ucl","UCL"),("xbar_cl","Centre line"),("xbar_lcl","LCL")]:
                fig.add_hline(y=limits[key], line_dash="dash", annotation_text=label)
            fig.update_layout(title="X-bar chart", xaxis_title="Subgroup", yaxis_title="Mean")
            st.plotly_chart(fig, use_container_width=True)
            fig2 = go.Figure()
            fig2.add_trace(go.Scatter(x=stats.subgroup, y=stats["range"], mode="lines+markers", name="Subgroup range"))
            for key, label in [("r_ucl","UCL"),("r_cl","Centre line"),("r_lcl","LCL")]:
                fig2.add_hline(y=limits[key], line_dash="dash", annotation_text=label)
            fig2.update_layout(title="R chart", xaxis_title="Subgroup", yaxis_title="Range")
            st.plotly_chart(fig2, use_container_width=True)
            st.caption("Limits are estimated from the selected data. Review process stability and assumptions before interpreting capability.")
            oos = [v for v in vals if v < lsl or v > usl]
            st.metric("Readings outside entered specification limits", len(oos))
        else:
            st.error("Not enough readings for the selected subgroup size.")

elif page == "Record measurement":
    st.subheader("Record a measurement")
    with st.form("measurement"):
        batch_id = st.text_input("Batch ID")
        product = st.text_input("Product code (used when creating a new batch)")
        characteristic = st.text_input("Characteristic")
        subgroup = st.number_input("Subgroup number", min_value=1, step=1)
        reading = st.number_input("Measured value", format="%.6f")
        unit = st.text_input("Unit")
        submit = st.form_submit_button("Save measurement")
    if submit:
        if not batch_id.strip() or not characteristic.strip():
            st.error("Batch ID and characteristic are required.")
        else:
            batch = session.scalar(select(Batch).where(Batch.batch_id == batch_id.strip()))
            if batch is None:
                batch = Batch(batch_id=batch_id.strip(), product_code=product.strip() or "Unspecified")
                session.add(batch)
            session.add(Measurement(batch_id=batch_id.strip(), characteristic=characteristic.strip(),
                                    subgroup=int(subgroup), reading=float(reading), unit=unit.strip()))
            session.commit()
            st.success("Measurement saved.")

elif page == "Batch records":
    st.subheader("Batch register")
    st.dataframe([{"Batch": b.batch_id, "Product": b.product_code, "Status": b.status, "Created": b.created_at}
                  for b in batches], use_container_width=True)
    st.caption("Batch status is descriptive only; this application does not authorise release or disposition.")

elif page == "Export":
    st.subheader("Export measurements")
    data = session.scalars(select(Measurement).order_by(Measurement.batch_id, Measurement.subgroup)).all()
    df = pd.DataFrame([{"Batch": r.batch_id, "Characteristic": r.characteristic, "Subgroup": r.subgroup,
                        "Reading": r.reading, "Unit": r.unit, "Recorded": r.created_at} for r in data])
    st.download_button("Download measurement CSV", df.to_csv(index=False), "quality_measurements.csv", "text/csv")
