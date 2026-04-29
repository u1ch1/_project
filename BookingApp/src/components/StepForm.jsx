import { useState } from 'react';

function StepForm({ data, onNext, onBack }) {
    const [name, setName] = useState(data.name);
    const [phone, setPhone] = useState(data.phone);

    const handleSubmit = () => {
        if (name && phone) {
            onNext({ name, phone });
        } else {
            alert("Заполните все поля");
        }
    };

    return (
        <div className="step">
            <h2>Ваши данные</h2>
            <p>Запись на <strong>{data.date}</strong></p>

            <input
                type="text"
                placeholder="Имя"
                value={name}
                onChange={(e) => setName(e.target.value)}
            />

            <input
                type="tel"
                placeholder="+7 (999) 000-00-00"
                value={phone}
                onChange={(e) => setPhone(e.target.value)}
            />

            <div className="button-group">
                <button onClick={onBack}>Назад</button>
                <button onClick={handleSubmit} className="primary">Записаться</button>
            </div>
        </div>
    );
}

export default StepForm;