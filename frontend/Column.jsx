import React from 'react';

function Column({ status, tasks }) {
  return (
    <div className="bg-gray-100 p-2 rounded">
      <h2 className="font-semibold mb-2">{status}</h2>
      {tasks.map(task => (
        <div key={task.id} className="bg-white p-2 mb-2 rounded shadow">
          <h3 className="font-bold">{task.title}</h3>
          <p>{task.description}</p>
          <p className="text-sm text-gray-500">Responsable: {task.responsible}</p>
        </div>
      ))}
    </div>
  );
}

export default Column;