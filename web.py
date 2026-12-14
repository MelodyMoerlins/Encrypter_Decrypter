from pyscript import when, web, display #type:ignore
from encrypt import encrypt
from decrypt import decrypt

@when("click", "#encrypt")
def handler():
    input_box = web.page["input_box"]
    input_text = input_box.value

    if input_text == "":
        return
    
    shift = web.page["shift"].value
    reorder = web.page["reorder"].value

    encrypted = encrypt(input_text,int(shift),int(reorder))

    output_box = web.page["output_box"]
    output_box.value = encrypted

@when("click", "#decrypt")
def handler():
    input_box = web.page["input_box"]
    input_text = input_box.value

    if input_text == "":
        return
    
    shift = web.page["shift"].value
    reorder = web.page["reorder"].value

    decrypted = decrypt(input_text,int(shift),int(reorder))


    output_box = web.page["output_box"]
    output_box.value = decrypted