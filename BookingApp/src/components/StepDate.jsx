const AVAILABLE_DATES = ["25 мая", "26 мая", "27 мая"];

function StepDate({ onNext }) {
    return (
        <div className="step">
            <h2>Выберите дату записи</h2>
            <div className="grid">
                {AVAILABLE_DATES.map((date) => (
                    <button
                        key={date}
                        onClick={() => onNext({ date })}
                        className="select-btn"
                    >
                        {date}
                    </button>
                ))}
            </div>
        </div>
    );
}

export default StepDate;