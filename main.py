import requests
import streamlit as st

# --- Streamlit Page Config ---
st.set_page_config(page_title="Domain Overview", layout="centered")

st.title("🌐 Domain Overview Tool")

# --- Input domain ---
domain = st.text_input("Enter a domain (e.g., techbullion.com)")

if st.button("Fetch Overview"):
    url = "https://app.neilpatel.com/api/domain_overview"
    params = {
        "domain": domain,
        "locId": "2586",
        "language": "en",
        "withKeywords": "true"
    }
    headers = {
        "accept": "application/json, text/plain, */*",
        "authorization": "Bearer app#unlogged__e8c8da0ce849008d6d0829d082c43e3f772feac8",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
    }

    response = requests.get(url, headers=headers, params=params)

    if response.status_code == 200:
        data = response.json()

        st.subheader(f"📊 Domain: {data.get('domain')}")

        # --- More compact 2-column layout ---
        col1, col2 = st.columns(2)

        with col1:
            st.metric("Organic Traffic", f"{data.get('traffic'):,}")
            st.metric("Organic Keywords", f"{data.get('organic'):,}")
            st.metric("Domain Authority", data.get("domainAuthority"))

        with col2:
            st.metric("Paid Traffic", f"{data.get('paidTraffic'):,}")
            st.metric("Paid Keywords", f"{data.get('paidKeywords'):,}")
            st.metric("Backlinks", f"{data.get('backlinks'):,}")

        st.divider()

        # Backlink breakdown in horizontal style
        st.subheader("🔗 Backlink Breakdown")
        colA, colB = st.columns(2)
        colA.success(f"Follow Links: {data.get('follow'):,}")
        colB.warning(f"NoFollow Links: {data.get('noFollow'):,}")

    else:
        st.error(f"API Error: {response.status_code}")
        st.text(response.text)


