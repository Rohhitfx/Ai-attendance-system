import os
from typing import Optional

import streamlit as st
from supabase import Client, create_client


def get_secret(key: str, default: Optional[str] = None) -> Optional[str]:
    """Read a config value from environment variables first, then st.secrets."""
    value = os.environ.get(key)
    if value:
        return value

    try:
        secret_value = st.secrets.get(key)
        if secret_value:
            return str(secret_value)
    except Exception:
        pass

    return default


SUPABASE_URL = get_secret("SUPABASE_URL")
SUPABASE_KEY = get_secret("SUPABASE_KEY")


def is_supabase_configured() -> bool:
    """Return True when both Supabase URL and API key are configured."""
    return bool(SUPABASE_URL and SUPABASE_KEY)


supabase: Optional[Client] = (
    create_client(SUPABASE_URL, SUPABASE_KEY) if is_supabase_configured() else None
)
