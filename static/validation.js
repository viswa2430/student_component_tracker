function validateMark() {
    let mark = document.getElementById("mark").value;
    if (mark < 0 || mark > 100) {
        alert("Mark should be between 0 and 100");
        return false;
    }
    return true;
}
