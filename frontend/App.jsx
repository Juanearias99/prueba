import React from "react";
import KanbanBoard from './components/KanbanBoard';

function App(){
    return (
        <div className= "p-4">
            <h1 className="text-2xl font-bold mb-4">Tablero Kanban</h1>
            <KanbanBoard/>
        </div>
    );
}

export default App;