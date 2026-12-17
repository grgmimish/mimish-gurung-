import os
import booking

def test_valid_booking(tmp_path, monkeypatch):
    monkeypatch.setattr(booking, "FILE_NAME", str(tmp_path / "test.csv"))
    result = booking.book_appointment("Ali", "2026-12-12", "10:00")
    assert "Success" in result

def test_duplicate_booking(tmp_path, monkeypatch):
    monkeypatch.setattr(booking, "FILE_NAME", str(tmp_path / "test.csv"))
    booking.book_appointment("Ali", "2026-12-12", "10:00")
    result = booking.book_appointment("Sara", "2026-12-12", "10:00")
    assert "already booked" in result

def test_invalid_date(tmp_path, monkeypatch):
    monkeypatch.setattr(booking, "FILE_NAME", str(tmp_path / "test.csv"))
    result = booking.book_appointment("Ali", "32/13/2026", "10:00")
    assert "Error" in result

def test_empty_name(tmp_path, monkeypatch):
    monkeypatch.setattr(booking, "FILE_NAME", str(tmp_path / "test.csv"))
    result = booking.book_appointment("   ", "2026-12-12", "11:00")
    assert "cannot be empty" in result