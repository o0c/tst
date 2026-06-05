const STORAGE_KEY = 'todos';

let todos = loadTodos();
let currentFilter = 'all';

const addForm = document.getElementById('addForm');
const todoInput = document.getElementById('todoInput');
const todoList = document.getElementById('todoList');
const footer = document.getElementById('footer');
const todoCount = document.getElementById('todoCount');
const clearCompletedBtn = document.getElementById('clearCompleted');
const filterBtns = document.querySelectorAll('.filter-btn');

function loadTodos() {
  try {
    const stored = localStorage.getItem(STORAGE_KEY);
    return stored ? JSON.parse(stored) : [];
  } catch {
    return [];
  }
}

function saveTodos() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(todos));
}

function generateId() {
  return Date.now().toString(36) + Math.random().toString(36).slice(2);
}

function getFilteredTodos() {
  switch (currentFilter) {
    case 'active':
      return todos.filter((t) => !t.completed);
    case 'completed':
      return todos.filter((t) => t.completed);
    default:
      return todos;
  }
}

function getActiveCount() {
  return todos.filter((t) => !t.completed).length;
}

function render() {
  const filtered = getFilteredTodos();

  if (todos.length === 0) {
    todoList.innerHTML = `
      <li class="empty-state">
        <div class="empty-state-icon">📝</div>
        <p>لا توجد مهام بعد</p>
        <p>أضف مهمتك الأولى أعلاه</p>
      </li>
    `;
    footer.hidden = true;
    return;
  }

  footer.hidden = false;
  const count = getActiveCount();
  todoCount.textContent = count === 1 ? 'مهمة واحدة متبقية' : `${count} مهام متبقية`;

  if (filtered.length === 0) {
    todoList.innerHTML = `
      <li class="empty-state">
        <p>لا توجد مهام في هذا التصنيف</p>
      </li>
    `;
    return;
  }

  todoList.innerHTML = filtered
    .map(
      (todo) => `
      <li class="todo-item ${todo.completed ? 'completed' : ''}" data-id="${todo.id}">
        <input
          type="checkbox"
          class="todo-checkbox"
          ${todo.completed ? 'checked' : ''}
          aria-label="إكمال المهمة"
        >
        <span class="todo-text">${escapeHtml(todo.text)}</span>
        <button type="button" class="todo-delete" aria-label="حذف المهمة">×</button>
      </li>
    `
    )
    .join('');
}

function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

function addTodo(text) {
  todos.unshift({
    id: generateId(),
    text: text.trim(),
    completed: false,
  });
  saveTodos();
  render();
}

function toggleTodo(id) {
  const todo = todos.find((t) => t.id === id);
  if (todo) {
    todo.completed = !todo.completed;
    saveTodos();
    render();
  }
}

function deleteTodo(id) {
  todos = todos.filter((t) => t.id !== id);
  saveTodos();
  render();
}

function clearCompleted() {
  todos = todos.filter((t) => !t.completed);
  saveTodos();
  render();
}

addForm.addEventListener('submit', (e) => {
  e.preventDefault();
  const text = todoInput.value.trim();
  if (!text) return;
  addTodo(text);
  todoInput.value = '';
  todoInput.focus();
});

todoList.addEventListener('click', (e) => {
  const item = e.target.closest('.todo-item');
  if (!item) return;

  const id = item.dataset.id;

  if (e.target.classList.contains('todo-checkbox')) {
    toggleTodo(id);
  } else if (e.target.classList.contains('todo-delete')) {
    deleteTodo(id);
  }
});

clearCompletedBtn.addEventListener('click', clearCompleted);

filterBtns.forEach((btn) => {
  btn.addEventListener('click', () => {
    filterBtns.forEach((b) => b.classList.remove('active'));
    btn.classList.add('active');
    currentFilter = btn.dataset.filter;
    render();
  });
});

render();
