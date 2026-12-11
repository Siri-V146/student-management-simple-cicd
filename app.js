const STORAGE_KEY = "simpleStudentRecords";
const form = document.getElementById("studentForm");
const rows = document.getElementById("studentRows");
const search = document.getElementById("search");
const count = document.getElementById("count");
const message = document.getElementById("message");

let students = JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]");

function saveStudents() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(students));
  renderStudents();
}

function renderStudents() {
  const term = search.value.trim().toLowerCase();
  const visible = students.filter(student =>
    [student.id, student.name, student.usn, student.department]
      .some(value => value.toLowerCase().includes(term))
  );
  rows.replaceChildren();
  visible.forEach(student => {
    const tr = document.createElement("tr");
    [student.id, student.name, student.usn, student.department, student.semester].forEach(value => {
      const td = document.createElement("td");
      td.textContent = value;
      tr.appendChild(td);
    });
    const action = document.createElement("td");
    const button = document.createElement("button");
    button.className = "delete";
    button.textContent = "Delete";
    button.addEventListener("click", () => {
      students = students.filter(item => item.id !== student.id);
      saveStudents();
      message.textContent = "Student deleted.";
    });
    action.appendChild(button);
    tr.appendChild(action);
    rows.appendChild(tr);
  });
  count.textContent = `Total students: ${students.length}`;
}

form.addEventListener("submit", event => {
  event.preventDefault();
  const student = {
    id: document.getElementById("studentId").value.trim(),
    name: document.getElementById("studentName").value.trim(),
    usn: document.getElementById("usn").value.trim(),
    department: document.getElementById("department").value,
    semester: document.getElementById("semester").value
  };
  if (students.some(item => item.id === student.id || item.usn === student.usn)) {
    message.textContent = "Student ID or USN already exists.";
    return;
  }
  students.push(student);
  saveStudents();
  form.reset();
  message.textContent = "Student added successfully.";
});

search.addEventListener("input", renderStudents);
renderStudents();
// Testing automatic Jenkins CI/CD triggering
//Demonstrating