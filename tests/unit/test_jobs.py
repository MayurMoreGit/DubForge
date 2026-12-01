import pytest
from dubforge.storage.jobs import JobStore

def test_job_lifecycle(tmp_path):
    store=JobStore(tmp_path/"jobs.db")
    job=store.start("en","hi")
    store.update(job,"mux")
    assert store.recent()[0]["status"]=="running"
    store.update(job,"complete","succeeded")
    row=JobStore(store.path).recent()[0]
    assert row["id"]==job and row["status"]=="succeeded"
    assert "transcript" not in row
    with pytest.raises(ValueError): store.recent(0)
