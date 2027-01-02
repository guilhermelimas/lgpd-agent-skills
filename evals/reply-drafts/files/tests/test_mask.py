from assistant.mask import mask


def test_masks_customer():
    text = "Sou Ana Exemplo, ana@example.com, (11) 91234-5678"
    assert mask(text, ["Ana Exemplo"]) == "Sou [NAME], [EMAIL], [PHONE]"
