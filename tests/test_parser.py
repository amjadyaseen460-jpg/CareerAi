from modules.resume_parser import extract_text
import pytest

def test_reject_unsupported():
    with pytest.raises(ValueError): extract_text('x.txt', b'hello')

def test_reject_empty():
    with pytest.raises(ValueError): extract_text('x.pdf', b'')
