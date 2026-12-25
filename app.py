"""ESTÜ Final Kampı — Bulut Bilişim Operatörlüğü çalışma platformu ve ders kodları arşivi.

Çalıştırma:  streamlit run app.py
"""

from datetime import date

import streamlit as st

st.set_page_config(page_title="ESTÜ Final Kampı", page_icon="🎓", layout="wide", initial_sidebar_state="collapsed")

from data.curriculum import COURSES, EXAM_START, QUESTIONS, TEMPLATES  # noqa: E402
from modules import page_cockpit, page_exam, page_lab, page_notes, state, ui  # noqa: E402

state.init()
ui.inject_css()

ui.hero("🎓 ESTÜ Final Kampı · Bulut Bilişim Operatörlüğü",
        f"{len(COURSES)} ders · {len(QUESTIONS)} final provası sorusu · {len(TEMPLATES)} ders kodu (C/C#)",
        (EXAM_START - date.today()).days)

st.segmented_control("Sayfa", state.PAGES, key="nav", label_visibility="collapsed")
current = state.track_navigation()

PAGES = {
    state.PAGE_COCKPIT: page_cockpit.render,
    state.PAGE_NOTES: page_notes.render,
    state.PAGE_LAB: page_lab.render,
    state.PAGE_EXAM: page_exam.render,
}
PAGES[current]()

st.caption("Ders içerikleri canvas_materyalleri/ klasöründeki PDF, PPTX, DOCX ve PNG dosyalarından derlenmiştir.")
