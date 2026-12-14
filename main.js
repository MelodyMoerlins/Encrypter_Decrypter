async function copy() {
    const text = document.getElementById("output_box").value;
    try{
        await navigator.clipboard.writeText(text);
    } catch (err) {
        return
    }
}

async function paste() {
    const text = await navigator.clipboard.readText();
    input = document.getElementById("input_box")
    input.value = text
}