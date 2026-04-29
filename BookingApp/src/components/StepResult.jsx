import { useState } from 'react';

function StepResult({ data }) {
    const [status, setStatus] = useState('idle'); // 'idle' | 'loading' | 'success' | 'error'

    const handleConfirm = async () => {
        setStatus('loading');

        try {
            const response = await fetch('https://caliber-amendable-economic.ngrok-free.dev', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data), // Наш объект {date, name, phone}
            });

            if (response.ok) {
                // Вибрируем (тактильный отклик)
                window.Telegram.WebApp.HapticFeedback.notificationOccurred('success');

                // Показываем красивое всплывающее окно самого Телеграма
                window.Telegram.WebApp.showPopup({
                    title: "Успешно!",
                    message: "Мастер ждет вас!",
                    buttons: [{ type: "ok" }]
                }, () => {
                    // Когда пользователь нажал ОК — закрываем приложение
                    window.Telegram.WebApp.close();
                });

            } else {
                throw new Error('Ошибка сервера');
            }
        } catch (error) {
            setStatus('error');
            window.Telegram.WebApp.showAlert("Ошибка при отправке данных");
        }
    };

    if (status === 'success') {
        return (
            <div className="step center">
                <h2>✅ Готово!</h2>
                <p>Вы успешно записаны. До встречи!</p>
            </div>
        );
    }

    return (
        <div className="step">
            <h2>Проверьте данные</h2>

            <div className="summary-card">
                <p><strong>Дата:</strong> {data.date}</p>
                <p><strong>Имя:</strong> {data.name}</p>
                <p><strong>Телефон:</strong> {data.phone}</p>
            </div>

            <p className="hint">
                Нажимая кнопку, вы подтверждаете запись.
            </p>

            <button
                className={`primary ${status === 'loading' ? 'disabled' : ''}`}
                onClick={handleConfirm}
                disabled={status === 'loading'}
            >
                {status === 'loading' ? 'Отправка...' : 'Подтвердить запись'}
            </button>

            {status === 'error' && (
                <button onClick={() => setStatus('idle')} style={{ marginTop: '10px' }}>
                    Попробовать снова
                </button>
            )}
        </div>
    );
}

export default StepResult;