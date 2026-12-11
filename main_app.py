
import streamlit as st


def show_access_screen(subscription_expired=False):

    if subscription_expired:
        heading = "Your free access has ended"
        message = (
            "Upgrade your subscription to restore "
            "full access to the application."
        )
        status = "SUBSCRIPTION EXPIRED"
        pricing = """
            <div style="margin:25px 0; padding:25px;
                        background:#1e293b; border-radius:15px;">
                <p style="color:#60a5fa;">PREMIUM PLAN</p>
                <h1 style="color:white;">$20 / month</h1>
                <p>✓ Full application access</p>
                <p>✓ All premium features</p>
                <p>✓ Technical support</p>
                <div style="background:#2563eb;
                            padding:15px; border-radius:8px;">
                    Contact us to purchase subscription
                </div>
            </div>
        """
    else:
        heading = "Application temporarily unavailable"
        message = (
            "The application encountered a technical issue. "
            "Please contact support to restore access."
        )
        status = "SERVICE UNAVAILABLE"
        pricing = ""

    st.markdown(
        f"""
        <div style="
            max-width:550px;
            margin:40px auto;
            padding:40px;
            background:#0f172a;
            border:1px solid #334155;
            border-radius:24px;
            text-align:center;
            color:white;
            box-shadow:0 10px 40px rgba(0,0,0,0.25);
            font-family:Arial,sans-serif;">

            <span style="
                background:#422d10;
                color:#fbbf24;
                padding:8px 16px;
                border-radius:20px;">
                {status}
            </span>

            <div style="font-size:65px;margin-top:25px;">
                🔒
            </div>

            <h1 style="color:white;">{heading}</h1>

            <p style="color:#94a3b8;font-size:17px;">
                {message}
            </p>

            {pricing}

            <hr style="border-color:#334155;">

            <p style="color:#94a3b8;font-size:13px;">
                Please contact your service provider.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.stop()
