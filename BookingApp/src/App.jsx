import { useState } from 'react';
import StepDate from './components/StepDate';
import StepForm from './components/StepForm';
import StepResult from './components/StepResult';

function App() {
  const [step, setStep] = useState(1);
  const [formData, setFormData] = useState({
    date: '',
    time: '',
    name: '',
    phone: ''
  });

  // Универсальная функция для обновления данных из любого шага
  const updateData = (newData) => {
    setFormData((prev) => ({ ...prev, ...newData }));
  };

  const nextStep = () => setStep(step + 1);
  const prevStep = () => setStep(step - 1);

  return (
      <div className="app-container">
        {step === 1 && (
            <StepDate
                onNext={(data) => { updateData(data); nextStep(); }}
            />
        )}

        {step === 2 && (
            <StepForm
                data={formData}
                onNext={(data) => { updateData(data); nextStep(); }}
                onBack={prevStep}
            />
        )}

        {step === 3 && (
            <StepResult data={formData} />
        )}
      </div>
  );
}

export default App;