# -*- coding: utf-8-sig -*-
"""
File: app.py
Description: Finalized Single-Page Digital Humanities Dashboard.
             Fully incorporates STS peer-review defenses, conceptual heuristics,
             epistemological boundary declarations, and expanded bibliographies.
"""
import streamlit as st
import pandas as pd
import os
import altair as alt

st.set_page_config(page_title="Socio-Technical Friction Archive", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
    <style>
    .academic-title { font-family: 'Georgia', serif; font-size: 2.3rem; color: #111827; text-align: center; margin-bottom: 8px; font-weight: 800; }
    .academic-subtitle { font-family: 'Helvetica', sans-serif; font-size: 1.1rem; color: #4B5563; text-align: center; margin-bottom: 40px; }
    .section-header { font-size: 1.45rem; color: #1F2937; border-bottom: 2px solid #E5E7EB; padding-bottom: 8px; margin-top: 45px; margin-bottom: 20px; font-weight: bold; }
    .narrative-body { font-size: 1.05rem; line-height: 1.8; color: #374151; text-align: justify; margin-bottom: 25px; word-break: keep-all; }
    .limitation-box { background-color: #F9FAFB; border-left: 4px solid #9CA3AF; padding: 20px; margin-bottom: 20px; border-radius: 0 8px 8px 0; }
    .limitation-title { font-weight: bold; color: #1F2937; margin-bottom: 6px; font-size: 1.05rem; }
    .reference-text { font-size: 0.95rem; color: #4B5563; line-height: 1.6; margin-bottom: 8px; }
    </style>
""", unsafe_allow_html=True)

if not os.path.exists("tfidf_trends.csv") or not os.path.exists("network_topology.csv"):
    st.error("🚨 Required datasets not found. Please execute 'process_pipeline.py' first.")
    st.stop()

df_tfidf = pd.read_csv("tfidf_trends.csv")
df_network = pd.read_csv("network_topology.csv")

st.markdown("<div class='academic-title'>The Historiography of Analog Labor Behind the Silicon Miracle</div>", unsafe_allow_html=True)
st.markdown("<div class='academic-subtitle'>A Computational Mapping of Socio-Technical Friction in South Korea's Resident Registration Computerization (1987-1995)</div>", unsafe_allow_html=True)


st.markdown("<div class='section-header'>1. Core Inquiry: Theoretical Translation of Institutional Friction</div>", unsafe_allow_html=True)
st.markdown("""
<p class='narrative-body'>
Official state white papers consistently linearize the late-1980s computerization of the resident registration network as an unmitigated technocratic triumph. This project challenges this sanitized state discourse by transplanting Benjamin Peters’ theoretical framework of <b>'institutional friction'</b> into modern Korean history.<br><br>
<b>Revised Thesis:</b> Rather than an automated leap of software efficiency, South Korea's network stabilization depended on the systematic transfer of institutional friction from central ministries to frontline terminal nodes. When widespread <b>legacy data inconsistencies</b> emerged due to premature political mandates, the system evaded collapse because the computational shock was absorbed by the invisible, nocturnal manual labor of low-ranking district office civil servants.
</p>
""", unsafe_allow_html=True)
st.markdown("<div class='section-header'>2. Mapping Discursive Salience: Archival Corpus TF-IDF Matrix</div>", unsafe_allow_html=True)
st.markdown("""
<p class='narrative-body'>
To track the visibility of administrative friction, we applied the Term Frequency-Inverse Document Frequency (TF-IDF) algorithm. <b>TF-IDF was explicitly selected over simple frequency analysis because it mathematically suppresses commonly recurring administrative vocabulary</b> (e.g., 'report', 'system'), thereby highlighting temporally distinctive terms associated with periods of institutional instability.
</p>
""", unsafe_allow_html=True)

df_melted = df_tfidf.melt(id_vars=['year'], value_vars=["Error", "Manual Labor", "Paralysis", "Success"], var_name='Keyword', value_name='TF-IDF Weight')
chart = alt.Chart(df_melted).mark_line(point=True).encode(
    x=alt.X('year:O', axis=alt.Axis(labelAngle=0, title='Year Tracked')), 
    y=alt.Y('TF-IDF Weight:Q', axis=alt.Axis(title='Discursive Salience (Normalized Weight)')),
    color=alt.Color('Keyword:N', legend=alt.Legend(title="Textual Focus Groupings", orient='bottom'))
).properties(height=350)
st.altair_chart(chart, use_container_width=True)

st.markdown("""
<p class='narrative-body'>
<b>Historical Chronology:</b> The 1989 prominence of <i>Error</i> corresponds precisely with the National Archives' metadata noting system instability. Furthermore, the extreme escalation of the <i>Manual Labor</i> metric in 1993 <b>strongly indicates a heightened discursive focus</b> during the Civilian Government's push to abolish manual processes, suggesting that frontline clerks were structurally forced to manually sanitize accumulated data errors.
</p>
""", unsafe_allow_html=True)


st.markdown("<div class='section-header'>3. Network Topology: A Conceptual Model of Friction Transfer</div>", unsafe_allow_html=True)
st.markdown("""
<p class='narrative-body'>
To avoid pseudo-mathematical determinism, we intentionally discard exact algorithmic calculations for the bureaucratic hierarchy. Instead, we introduce the <b>Conceptual Friction Absorption Index (FAI)</b>. FAI operates strictly as a theoretical vector diagram to visualize the asymmetrical distribution of administrative burdens. It maps empirical workload indicators (identified via text mining) inversely against structural routing centrality.
</p>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1.2])
with col1:
    st.graphviz_chart("""
    digraph Bureaucracy {
        rankdir=TB; node [shape=box, style="filled,rounded", fontname="Helvetica", fontsize=10];
        MHA [label="Ministry of Home Affairs\\n[Central Commander]", fillcolor="#E5E7EB"];
        MUN [label="Regional Municipalities\\n[Intermediary Relay]", fillcolor="#F3F4F6"];
        FDO [label="Frontline District Offices\\n[Terminal Human Buffer]", fillcolor="#FEE2E2", color="#DC2626", penwidth=2, fontcolor="#991B1B"];
        CIT [label="Citizens\\n[End Users]", fillcolor="#ffffff"];
        MHA -> MUN [label=" Strategic Directives"]; MUN -> FDO [label=" Forwards Accumulated Errors"]; FDO -> CIT [label=" Delivers Filtered Output"];
    }
    """)
with col2:
    st.dataframe(df_network.rename(columns={
        "node_id": "ID", "label": "Bureaucratic Actor Node", 
        "betweenness_centrality": "Routing Centrality", 
        "friction_absorption_index": "Conceptual FAI", "structural_role": "Structural Mandate"
    }), hide_index=True, use_container_width=True)

st.markdown("""
<p class='narrative-body'>
<b>The Asymmetric Paradox:</b> The central node controls policy routing with the highest centrality, yet remains structurally insulated. At the terminal district office node, routing centrality drops to its lowest point while the conceptual Friction Absorption Index reaches its maximum. This heuristic visually demonstrates Benjamin Peters' theory: South Korea succeeded not because friction disappeared, but because it was successfully localized and transferred downward.
</p>
""", unsafe_allow_html=True)


st.markdown("<div class='section-header'>4. Methodological Limitations & Epistemological Boundaries</div>", unsafe_allow_html=True)

st.markdown("""
<div class='limitation-box'>
    <div class='limitation-title'>① Epistemological Boundaries of TF-IDF (Discourse vs. Physical Reality)</div>
    <div class='narrative-body' style='margin-bottom:0; font-size:0.95rem;'>
    The text mining matrix measures <b>discursive salience, not physical volume or absolute frequency</b>. A spike in the 'Manual Labor' weight indicates that this phenomenon intensely dominated contemporary administrative concerns. It does not provide a direct measure of actual labor hours on the ground, but captures the historical moments when socio-technical friction escalated into institutional discourse.
    </div>
</div>
<div class='limitation-box'>
    <div class='limitation-title'>② The Conceptual Nature of FAI and Network Topologies</div>
    <div class='narrative-body' style='margin-bottom:0; font-size:0.95rem;'>
    The 4-node network and the <b>Conceptual Friction Absorption Index (FAI) are not validated empirical administrative metrics</b>. They are macro-heuristic frameworks introduced strictly to visualize friction transfer. Because calculating absolute Betweenness Centrality on a deterministic tree graph yields mathematically trivial absolutes, this project relies on relative structural roles to illustrate the socio-technical paradox of power versus operational vulnerability.
    </div>
</div>
<div class='limitation-box'>
    <div class='limitation-title'>③ The Archival Gap and Selective Omission Bias</div>
    <div class='narrative-body' style='margin-bottom:0; font-size:0.95rem;'>
    Institutional state archives exhibit a natural 'success bias,' systematically filtering out qualitative human cost. While the 1993 legal decree's explicit mention of 'abolishing manual processing' serves as strong circumstantial evidence of legacy data inconsistencies, definitively quantifying this friction requires future expansion into oral history interviews with retired civil servants to recover direct labor-hour testimonies.
    </div>
</div>
""", unsafe_allow_html=True)


st.markdown("<div class='section-header'>5. References & Interdisciplinary Bibliography</div>", unsafe_allow_html=True)
st.markdown("""
<div class='reference-text'>
<b>[Primary Archival Sources]</b><br>
1. <b>National Archives of Korea.</b> (1989-1995). Declassified records on the Resident Registration Project and Information System Frameworks. Subject IDs: 002030, 001975, 001951.<br>
2. <b>National Law Information Center.</b> (1993). <i>Reason for Amendment of the Resident Registration Act Enforcement Decree</i>. Presidential Decree No. 14041.<br>
3. <b>BIGKinds (Korea Press Foundation).</b> (1987-1995). Historical News Corpus tracking socio-technical friction.<br><br>

<b>[Science & Technology Studies (STS) and Digital Humanities]</b><br>
4. <b>Peters, B.</b> (2016). <i>How Not to Network a Nation: The Uneasy History of the Soviet Internet</i>. MIT Press. (Framework for 'Institutional Friction').<br>
5. <b>Star, S. L.</b> (1999). <i>The Ethnography of Infrastructure</i>. American Behavioral Scientist, 43(3), 377-391. (Theoretical basis for the "invisible labor" of information infrastructures).<br>
6. <b>Graham, S., Milligan, I., & Weingart, S.</b> (2015). <i>Exploring Big Historical Data: The Historian's Macroscope</i>. Imperial College Press. (Methodological justification for utilizing TF-IDF over simple historical frequency counts).<br><br>

<b>[Korean Historical & Administrative Context]</b><br>
7. <b>Oh, M., & Larson, J. F.</b> (2011). <i>Digital Development in Korea: Building an Information Society</i>. Routledge.<br>
8. <b>Ahn, M. J.</b> (2011). <i>Adoption of E-Government in South Korea: A Case Study of the Resident Registration System</i>. Public Administration Review.
</div>
""", unsafe_allow_html=True)

st.markdown("<br><hr>", unsafe_allow_html=True)
st.caption("Introduction to Digital History (KAIST). Seongbin Byun _ 20250359.")