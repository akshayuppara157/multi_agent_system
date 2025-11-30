# Integration stubs - replace with real implementations if needed.

def create_google_event_stub(summary, start_time, end_time, attendees=None):
    return {
        "status": "created_stub",
        "summary": summary,
        "start_time": start_time,
        "end_time": end_time,
        "attendees": attendees or []
    }

def update_notion_record_stub(page_id, properties):
    return {"status": "updated_stub", "page_id": page_id, "properties": properties}
