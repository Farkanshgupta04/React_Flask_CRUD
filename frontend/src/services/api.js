import axios from 'axios';

const API_BASE_URL = '/api';

// Task API calls
export const getTasks = async () => {
  const response = await axios.get(`${API_BASE_URL}/tasks`);
  return response.data;
};

export const getTask = async (id) => {
  const response = await axios.get(`${API_BASE_URL}/tasks/${id}`);
  return response.data;
};

export const createTask = async (taskData) => {
  const response = await axios.post(`${API_BASE_URL}/tasks`, taskData);
  return response.data;
};

export const updateTask = async (id, taskData) => {
  const response = await axios.put(`${API_BASE_URL}/tasks/${id}`, taskData);
  return response.data;
};

export const deleteTask = async (id) => {
  const response = await axios.delete(`${API_BASE_URL}/tasks/${id}`);
  return response.data;
};

// Comment API calls
export const getComments = async (taskId) => {
  const response = await axios.get(`${API_BASE_URL}/comments/task/${taskId}`);
  return response.data;
};

export const createComment = async (commentData) => {
  const response = await axios.post(`${API_BASE_URL}/comments`, commentData);
  return response.data;
};

export const updateComment = async (id, commentData) => {
  const response = await axios.put(`${API_BASE_URL}/comments/${id}`, commentData);
  return response.data;
};

export const deleteComment = async (id) => {
  const response = await axios.delete(`${API_BASE_URL}/comments/${id}`);
  return response.data;
};
