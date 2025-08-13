import { create } from 'zustand';
import axios from 'axios';

export const useStore = create(set => ({
  tasks: [],
  fetchTasks: async () => {
    const res = await axios.get('http://localhost:8000/tasks');
    set({ tasks: res.data });
  },
}));