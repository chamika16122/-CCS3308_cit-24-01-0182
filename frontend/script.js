const API_URL = 'http://localhost:5000/api';
const todoList = document.getElementById('todoList');
const addBtn = document.getElementById('addBtn');
const todoTitle = document.getElementById('todoTitle');
const todoDesc = document.getElementById('todoDesc');
const status = document.getElementById('status');

document.addEventListener('DOMContentLoaded', () => {
    console.log('🚀 Todo Application Started');
    loadTodos();
    setInterval(loadTodos, 5000);
    addBtn.addEventListener('click', addTodo);
    todoTitle.addEventListener('keypress', (e) => { if (e.key === 'Enter') addTodo(); });
});

async function loadTodos() {
    try {
        updateStatus('Loading todos...', false);
        const response = await fetch(`${API_URL}/todos`);
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        const todos = await response.json();
        renderTodos(todos);
        updateStatus(`${todos.length} todos loaded`, true);
    } catch (error) {
        console.error('❌ Error loading todos:', error);
        updateStatus('❌ Failed to load todos. Check your connection.', false);
    }
}

function renderTodos(todos) {
    todoList.innerHTML = '';
    if (!todos || todos.length === 0) {
        todoList.innerHTML = '<li style="text-align: center; color: #999; padding: 30px 20px; font-style: italic;">📭 No todos yet. Add one above!</li>';
        return;
    }
    todos.forEach((todo) => {
        const li = document.createElement('li');
        li.className = `todo-item ${todo.completed ? 'completed' : ''}`;
        const createdDate = new Date(todo.created_at);
        const dateString = createdDate.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric', hour: '2-digit', minute: '2-digit' });
        li.innerHTML = `
            <div class="todo-content">
                <div class="todo-title">${escapeHtml(todo.title)}</div>
                ${todo.description ? `<div class="todo-desc">${escapeHtml(todo.description)}</div>` : ''}
                <div class="todo-date">${dateString}</div>
            </div>
            <div class="todo-actions">
                <button class="btn btn-check" onclick="toggleTodo(${todo.id}, ${!todo.completed})">${todo.completed ? '↩️ Undo' : '✓ Done'}</button>
                <button class="btn btn-delete" onclick="deleteTodo(${todo.id})">🗑️ Delete</button>
            </div>
        `;
        todoList.appendChild(li);
    });
}

async function addTodo() {
    const title = todoTitle.value.trim();
    const description = todoDesc.value.trim();
    if (!title) {
        updateStatus('⚠️ Please enter a todo title', false);
        todoTitle.focus();
        return;
    }
    if (title.length > 255) {
        updateStatus('⚠️ Title is too long (max 255 characters)', false);
        return;
    }
    try {
        updateStatus('Creating todo...', false);
        const response = await fetch(`${API_URL}/todos`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ title, description: description || null })
        });
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Failed to create todo');
        }
        todoTitle.value = '';
        todoDesc.value = '';
        todoTitle.focus();
        await loadTodos();
        updateStatus('✅ Todo created successfully!', true);
    } catch (error) {
        console.error('❌ Error creating todo:', error);
        updateStatus(`❌ ${error.message}`, false);
    }
}

async function toggleTodo(id, completed) {
    try {
        const action = completed ? 'marking as complete' : 'marking as pending';
        updateStatus(`${action}...`, false);
        const response = await fetch(`${API_URL}/todos/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ completed })
        });
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Failed to update todo');
        }
        console.log(`✓ Todo ${id} marked as ${completed ? 'complete' : 'pending'}`);
        await loadTodos();
    } catch (error) {
        console.error('❌ Error updating todo:', error);
        updateStatus(`❌ Failed to update todo: ${error.message}`, false);
        loadTodos();
    }
}

async function deleteTodo(id) {
    if (!confirm('Are you sure you want to delete this todo?')) return;
    try {
        updateStatus('Deleting todo...', false);
        const response = await fetch(`${API_URL}/todos/${id}`, { method: 'DELETE' });
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Failed to delete todo');
        }
        console.log(`✓ Todo ${id} deleted`);
        await loadTodos();
        updateStatus('✅ Todo deleted successfully!', true);
    } catch (error) {
        console.error('❌ Error deleting todo:', error);
        updateStatus(`❌ Failed to delete todo: ${error.message}`, false);
        loadTodos();
    }
}

function updateStatus(message, showSpinner = true) {
    status.className = 'status';
    if (showSpinner) {
        status.innerHTML = `<span class="spinner"></span> ${message}`;
    } else {
        status.textContent = message;
    }
}

function escapeHtml(unsafe) {
    if (!unsafe) return '';
    const div = document.createElement('div');
    div.textContent = unsafe;
    return div.innerHTML;
}
