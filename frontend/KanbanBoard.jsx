import React, { useEffect } from "react";
import { useStore } from '../store';
import Column from './Column';

const statutes = ['Creado', 'En progreso', 'Bloqueado', 'Finalizado', 'Cancelada'];

function KanbanBoard(){
    const { tasks, fetchTasks } = useStore();

    useEffect(() => {
      fetchTasks();
    }, []);

    return(
        <div className="grid grid-cols-5 gap-4">
            {statuses.map(status => (
                <Column key={status} status={status} tasks={tasks.filter(t => t.status === status)} />
            ))}
        </div>
    );
}
export default KanbanBoard;