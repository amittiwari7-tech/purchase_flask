function addRow() {
    let table = document.querySelector("#invoiceTable tbody");

    let row = `
    <tr>
        <td><input type="text" name="item_name[]"></td>
        <td><input type="number" value="1" oninput="calc(this)" name="qty[]"></td>
        <td><input type="number" value="0" oninput="calc(this)" name="rate[]"></td>
        <td><input type="number" value="18" oninput="calc(this)" name="gst_rate[]"></td>
        <td><input type="number" readonly name="gst_amt[]"></td>
        <td><input type="number" readonly name="total[]"></td>
        <td>
            <button class="btn-delete" onclick="deleteRow(this)">
                <i class="fa-solid fa-trash"></i>
            </button>
        </td>
    </tr>
    `;

    table.insertAdjacentHTML("beforeend", row);
}

function deleteRow(btn) {
    btn.closest("tr").remove();
    calculateGrandTotal();
}

function calc(input) {
    let row = input.closest("tr");
    let qty = row.cells[1].querySelector("input").value;
    let rate = row.cells[2].querySelector("input").value;
    let gst = row.cells[3].querySelector("input").value;

    let gstAmt = (qty * rate) * (gst / 100);
    let total = (qty * rate) + gstAmt;

    row.cells[4].querySelector("input").value = gstAmt.toFixed(2);
    row.cells[5].querySelector("input").value = total.toFixed(2);

    calculateGrandTotal();
}

function calculateGrandTotal() {
    let total = 0;
    document.querySelectorAll("#invoiceTable tbody tr").forEach(row => {
        let val = parseFloat(row.cells[5].querySelector("input").value || 0);
        total += val;
    });

    document.getElementById("grandTotal").innerText = total.toFixed(2);
}


document.getElementById('add').addEventListener('click',()=>{
    document.querySelector('.container').classList.toggle('active')
})