/**
 * Kanban Task Board Application Logic
 * Pure ES6 JavaScript - LocalStorage Powered
 */

const STORAGE_KEY = 'kanban_tasks_v1';

// Initial sample tasks if user opens board for first time
const SAMPLE_TASKS = [
    {
        id: 'task-1',
        title: 'Configure GitHub Repository & Branching',
        desc: 'Set up main, develop, and feature branches for Git workflow.',
        priority: 'high',
        status: 'done'
    },
    {
        id: 'task-2',
        title: 'Build Nginx Docker Container',
        desc: 'Create optimized Dockerfile and build static application container.',
        priority: 'high',
        status: 'in-progress'
    },
    {
        id: 'task-3',
        title: 'Provision AWS Infrastructure with Terraform',
        desc: 'Write Terraform modules for VPC, Subnets, and EKS Kubernetes cluster.',
        priority: 'medium',
        status: 'todo'
    },
    {
        id: 'task-4',
        title: 'Set up Jenkins Pipeline & Kubernetes Rolling Deployments',
        desc: 'Automate build, test, image push, and kubectl rollout via Jenkinsfile.',
        priority: 'medium',
        status: 'todo'
    }
];

// App State
let tasks = [];
let draggedTaskId = null;

// DOM Elements
const btnAddTask = document.getElementById('btn-add-task');
const btnClearCompleted = document.getElementById('btn-clear-completed');
const taskModal = document.getElementById('task-modal');
const btnCloseModal = document.getElementById('btn-close-modal');
const btnCancelTask = document.getElementById('btn-cancel-task');
const taskForm = document.getElementById('task-form');
const modalTitle = document.getElementById('modal-title');

const taskIdInput = document.getElementById('task-id');
const taskTitleInput = document.getElementById('task-title');
const taskDescInput = document.getElementById('task-desc');
const taskPriorityInput = document.getElementById('task-priority');
const taskStatusInput = document.getElementById('task-status');

const listTodo = document.getElementById('list-todo');
const listInProgress = document.getElementById('list-in-progress');
const listDone = document.getElementById('list-done');

const countTodo = document.getElementById('count-todo');
const countInProgress = document.getElementById('count-in-progress');
const countDone = document.getElementById('count-done');

const statTotal = document.getElementById('stat-total');
const statTodo = document.getElementById('stat-todo');
const statInProgress = document.getElementById('stat-in-progress');
const statDone = document.getElementById('stat-done');

// Initialize App
document.addEventListener('DOMContentLoaded', () => {
    loadTasks();
    setupEventListeners();
    setupDragAndDrop();
    renderBoard();
});

// Load tasks from LocalStorage or default samples
function loadTasks() {
    const saved = localStorage.getItem(STORAGE_KEY);
    if (saved) {
        try {
            tasks = JSON.parse(saved);
        } catch (e) {
            console.error("Failed to parse tasks from localStorage", e);
            tasks = [...SAMPLE_TASKS];
        }
    } else {
        tasks = [...SAMPLE_TASKS];
        saveTasks();
    }
}

// Save tasks to LocalStorage
function saveTasks() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(tasks));
    updateStats();
}

// Render Board Tasks into corresponding columns
function renderBoard() {
    listTodo.innerHTML = '';
    listInProgress.innerHTML = '';
    listDone.innerHTML = '';

    tasks.forEach(task => {
        const card = createTaskCard(task);
        if (task.status === 'todo') {
            listTodo.appendChild(card);
        } else if (task.status === 'in-progress') {
            listInProgress.appendChild(card);
        } else if (task.status === 'done') {
            listDone.appendChild(card);
        }
    });

    updateStats();
}

// Create DOM Task Card
function createTaskCard(task) {
    const card = document.createElement('div');
    card.className = 'task-card';
    card.setAttribute('draggable', 'true');
    card.setAttribute('data-id', task.id);

    const badgeClass = `badge-${task.priority}`;

    card.innerHTML = `
        <div class="task-card-header">
            <div class="task-title">${escapeHtml(task.title)}</div>
            <span class="task-badge ${badgeClass}">${task.priority}</span>
        </div>
        ${task.desc ? `<p class="task-desc">${escapeHtml(task.desc)}</p>` : ''}
        <div class="task-actions">
            <button class="btn-icon btn-edit" title="Edit Task">✏️</button>
            <button class="btn-icon btn-delete" title="Delete Task">🗑️</button>
        </div>
    `;

    // Edit button click
    card.querySelector('.btn-edit').addEventListener('click', (e) => {
        e.stopPropagation();
        openEditModal(task);
    });

    // Delete button click
    card.querySelector('.btn-delete').addEventListener('click', (e) => {
        e.stopPropagation();
        deleteTask(task.id);
    });

    // Drag events on card
    card.addEventListener('dragstart', (e) => {
        draggedTaskId = task.id;
        card.classList.add('dragging');
        e.dataTransfer.setData('text/plain', task.id);
    });

    card.addEventListener('dragend', () => {
        card.classList.remove('dragging');
        draggedTaskId = null;
    });

    return card;
}

// Drag & Drop Setup for Columns
function setupDragAndDrop() {
    const columns = document.querySelectorAll('.kanban-column');

    columns.forEach(col => {
        const list = col.querySelector('.task-list');

        list.addEventListener('dragover', (e) => {
            e.preventDefault();
            list.classList.add('drag-over');
        });

        list.addEventListener('dragleave', () => {
            list.classList.remove('drag-over');
        });

        list.addEventListener('drop', (e) => {
            e.preventDefault();
            list.classList.remove('drag-over');
            const targetStatus = col.getAttribute('data-status');
            if (draggedTaskId && targetStatus) {
                moveTask(draggedTaskId, targetStatus);
            }
        });
    });
}

// Move Task to new status column
function moveTask(id, newStatus) {
    const task = tasks.find(t => t.id === id);
    if (task && task.status !== newStatus) {
        task.status = newStatus;
        saveTasks();
        renderBoard();
    }
}

// Update counters and statistics
function updateStats() {
    const todoCount = tasks.filter(t => t.status === 'todo').length;
    const inProgressCount = tasks.filter(t => t.status === 'in-progress').length;
    const doneCount = tasks.filter(t => t.status === 'done').length;
    const totalCount = tasks.length;

    countTodo.textContent = todoCount;
    countInProgress.textContent = inProgressCount;
    countDone.textContent = doneCount;

    statTotal.textContent = totalCount;
    statTodo.textContent = todoCount;
    statInProgress.textContent = inProgressCount;
    statDone.textContent = doneCount;
}

// Event Listeners setup
function setupEventListeners() {
    btnAddTask.addEventListener('click', openAddModal);
    btnCloseModal.addEventListener('click', closeModal);
    btnCancelTask.addEventListener('click', closeModal);

    taskModal.addEventListener('click', (e) => {
        if (e.target === taskModal) closeModal();
    });

    taskForm.addEventListener('submit', (e) => {
        e.preventDefault();
        saveTaskFromForm();
    });

    btnClearCompleted.addEventListener('click', () => {
        if (confirm('Are you sure you want to delete all completed (Done) tasks?')) {
            tasks = tasks.filter(t => t.status !== 'done');
            saveTasks();
            renderBoard();
        }
    });
}

// Modal Handlers
function openAddModal() {
    modalTitle.textContent = 'Add New Task';
    taskIdInput.value = '';
    taskForm.reset();
    taskStatusInput.value = 'todo';
    taskModal.classList.add('active');
}

function openEditModal(task) {
    modalTitle.textContent = 'Edit Task';
    taskIdInput.value = task.id;
    taskTitleInput.value = task.title;
    taskDescInput.value = task.desc || '';
    taskPriorityInput.value = task.priority;
    taskStatusInput.value = task.status;
    taskModal.classList.add('active');
}

function closeModal() {
    taskModal.classList.remove('active');
}

// Form Submit Handler
function saveTaskFromForm() {
    const id = taskIdInput.value;
    const title = taskTitleInput.value.trim();
    const desc = taskDescInput.value.trim();
    const priority = taskPriorityInput.value;
    const status = taskStatusInput.value;

    if (!title) return;

    if (id) {
        // Edit existing task
        const task = tasks.find(t => t.id === id);
        if (task) {
            task.title = title;
            task.desc = desc;
            task.priority = priority;
            task.status = status;
        }
    } else {
        // Create new task
        const newTask = {
            id: 'task-' + Date.now(),
            title,
            desc,
            priority,
            status
        };
        tasks.push(newTask);
    }

    saveTasks();
    renderBoard();
    closeModal();
}

// Delete single task
function deleteTask(id) {
    if (confirm('Are you sure you want to delete this task?')) {
        tasks = tasks.filter(t => t.id !== id);
        saveTasks();
        renderBoard();
    }
}

// Utility HTML escaper
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
