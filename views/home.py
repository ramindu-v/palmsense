import html

import streamlit as st

from palmsense.ui import active_threshold, bento, card, disclaimer, flow, home_hero, page_link_to, section


def _plan(key: str, tag: str, title: str, items: list[str], link_key: str, link_label: str):
    """A plan panel built on a keyed container so the CSS matches on any Streamlit version."""
    with st.container(key=f"ps-box-{key}"):
        li = "".join(f"<li>{i}</li>" for i in items)
        st.markdown(
            f"<div class='ps-kicker'>{html.escape(tag)}</div>"
            f"<div class='ps-plan-title'>{title}</div>"
            f"<ul class='ps-list'>{li}</ul>",
            unsafe_allow_html=True,
        )
        page_link_to(link_key, link_label)


def render():
    home_hero(
        "PalmSense / biometric console",
        "Your palm is the password",
        "Your lines are the story.",
        "Classical computer vision turns the ridges and creases of your palm into an encrypted template for "
        "sign-in, and into a grounded AI palm reading in English, Sinhala and Tamil.",
        tags=[("Stages", "12"), ("Features", "1,184"), ("Threshold", f"{active_threshold():.2f}"), ("Photos kept", "0")],
    )

    section("System at a glance", "What happens to a palm photo, in numbers.")
    bento()

    auth_user = st.session_state.get("auth_user")
    auth_role = st.session_state.get("auth_role", "user")

    section("Get started", "Try the guest preview, or sign in for the complete experience.")
    c1, c2 = st.columns(2, gap="large")
    with c1:
        _plan(
            "free", "Guest",
            "Free preview",
            [
                "<b>No account needed</b> — start immediately",
                "<b>Single-palm</b> line detection",
                "<b>Basic preview</b> of heart, head, life and fate lines",
                "Upgrade to a full account at any time",
            ],
            "reading", "Start free preview",
        )
    with c2:
        if auth_user:
            badge = "Administrator" if auth_role == "admin" else "Member"
            _plan(
                "member", badge,
                f"Welcome back, {html.escape(str(auth_user))}",
                [
                    "<b>Dual-palm</b> high-accuracy analysis",
                    "<b>Full 8-section report</b> in three languages",
                    "<b>Ask PalmSense</b> context-aware assistant",
                    "<b>Email delivery</b> and downloadable <code>.md</code> report",
                ],
                "admin" if auth_role == "admin" else "reading",
                "Open admin panel" if auth_role == "admin" else "Open full palm reading",
            )
        else:
            _plan(
                "signin", "Full access",
                "Sign in or create an account",
                [
                    "<b>Password and palm biometrics</b> — sign in with either",
                    "<b>Dual-palm</b> analysis with left–right comparison",
                    "<b>Full 8-section report</b> in three languages",
                    "<b>Email delivery</b> plus the Ask PalmSense assistant",
                ],
                "auth", "Sign in or create account",
            )

    section("How it works", "From photo to reading in three steps.")
    h1, h2, h3 = st.columns(3)
    with h1:
        card("01", "Capture", "Upload or take a photo of each palm. Image quality is checked automatically.")
    with h2:
        card("02", "Analyse", "Computer vision locates the visible lines and measures length, shape and clarity.")
    with h3:
        card("03", "Interpret", "A palmistry-trained model writes your reading, and you can ask follow-up questions.")

    section("Capture guidance", "Good photos give clearer line detection.")
    t1, t2, t3, t4 = st.columns(4)
    with t1:
        card("A", "Open palm", "Palm facing the camera, fingers pointing up and slightly apart.")
    with t2:
        card("B", "Plain background", "A dark, plain surface makes the hand easy to separate.")
    with t3:
        card("C", "Even lighting", "Daylight or a bright room. No flash and no strong shadows.")
    with t4:
        card("D", "Whole hand in frame", "Keep the full hand visible and the camera steady.")

    section("Processing pipeline", "One unified 12-stage pipeline serves both security and palmistry.")
    flow(["Acquisition & EXIF", "YCrCb + Otsu mask", "Valley alignment", "Distance-transform ROI",
          "CLAHE + black-hat", "Uniform LBP", "RANSAC lines & RAG"])

    st.write("")
    disclaimer(
        "Palmistry readings are for entertainment and reflection only and are not scientifically validated. "
        "For high-security accounts, pair biometric sign-in with a strong password."
    )