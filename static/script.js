// 1. Sorting Function logic
let sortDirections = [false, false, false, false, false, false];

function sortTable(columnIndex, isCurrency) {
    const tbody = document.getElementById("table-body");
    const rows = Array.from(tbody.querySelectorAll("tr"));

    sortDirections[columnIndex] = !sortDirections[columnIndex];
    const ascending = sortDirections[columnIndex];

    if (rows.length === 1 && rows[0].innerText.includes("Your wishlist is empty")) return;

    rows.sort((a, b) => {
        let valA = a.cells[columnIndex].innerText.trim();
        let valB = b.cells[columnIndex].innerText.trim();

        if (isCurrency) {
            valA = valA === '--' ? 0 : parseFloat(valA.replace(/[^0-9.-]+/g, ""));
            valB = valB === '--' ? 0 : parseFloat(valB.replace(/[^0-9.-]+/g, ""));
            return ascending ? valA - valB : valB - valA;
        } else {
            return ascending ? valA.localeCompare(valB) : valB.localeCompare(valA);
        }
    });

    tbody.append(...rows);
}

// 2. Export to True Excel (.xlsx) using SheetJS
function exportExcel() {
    let table = document.querySelector("table");
    let clonedTable = table.cloneNode(true);

    let rows = clonedTable.querySelectorAll("tr");
    rows.forEach(row => {
        if (row.lastElementChild) {
            row.removeChild(row.lastElementChild);
        }
    });

    let workbook = XLSX.utils.table_to_book(clonedTable, { sheet: "My Wishlist" });
    XLSX.writeFile(workbook, "My_Wishlist.xlsx");
}

// 3. Export to PDF
function exportPDF() {
    const ignoreElements = document.querySelectorAll('.export-ignore');
    ignoreElements.forEach(el => el.style.display = 'none');

    const element = document.getElementById('wishlist-table-container');
    const opt = {
        margin: 0.5,
        filename: 'My_Wishlist.pdf',
        image: { type: 'jpeg', quality: 0.98 },
        html2canvas: { scale: 2 },
        jsPDF: { unit: 'in', format: 'letter', orientation: 'landscape' }
    };

    html2pdf().set(opt).from(element).save().then(() => {
        ignoreElements.forEach(el => el.style.display = '');
    });
}