document.addEventListener('DOMContentLoaded', function() {
    const requestForm = document.getElementById('requestForm');
    const phoneInput = document.getElementById('phone');

    // Маска для телефона
    phoneInput.addEventListener('input', function(e) {
        let value = e.target.value.replace(/\D/g, '');
        
        if (value.length > 0) {
            if (value.length <= 3) {
                value = value;
            } else if (value.length <= 6) {
                value = `(${value.slice(0, 3)}) ${value.slice(3)}`;
            } else if (value.length <= 8) {
                value = `(${value.slice(0, 3)}) ${value.slice(3, 6)}-${value.slice(6)}`;
            } else {
                value = `(${value.slice(0, 3)}) ${value.slice(3, 6)}-${value.slice(6, 8)}-${value.slice(8, 10)}`;
            }
        }
        
        e.target.value = value;
    });

    // Обработка отправки формы
    requestForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        if (validateForm()) {
            submitFormViaAjax();
        }
    });

    // Валидация формы
    function validateForm() {
        let isValid = true;
        const fields = [
            { id: 'fullname', name: 'ФИО' },
            { id: 'phone', name: 'Телефон' },
            { id: 'address', name: 'Адрес' },
            { id: 'category', name: 'Категория проблемы' },
            { id: 'description', name: 'Описание проблемы' }
        ];

        // Удаляем предыдущие сообщения об ошибках
        document.querySelectorAll('.error-message').forEach(el => el.remove());
        document.querySelectorAll('.form-group').forEach(el => el.classList.remove('error'));

        // Проверка обязательных полей
        fields.forEach(field => {
            const element = document.getElementById(field.id);
            if (!element.value.trim()) {
                showError(element, `${field.name} - обязательное поле`);
                isValid = false;
            }
        });

        // Валидация email
        const email = document.getElementById('email').value;
        if (email && !isValidEmail(email)) {
            showError(document.getElementById('email'), 'Введите корректный email адрес');
            isValid = false;
        }

        // Валидация телефона
        const phone = document.getElementById('phone').value;
        if (phone && !isValidPhone(phone)) {
            showError(document.getElementById('phone'), 'Введите корректный номер телефона');
            isValid = false;
        }

        return isValid;
    }

    function isValidEmail(email) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailRegex.test(email);
    }

    function isValidPhone(phone) {
        const phoneRegex = /^\(\d{3}\) \d{3}-\d{2}-\d{2}$/;
        return phoneRegex.test(phone);
    }

    function showError(element, message) {
        element.classList.add('error');
        const errorDiv = document.createElement('div');
        errorDiv.className = 'error-message';
        errorDiv.style.color = 'red';
        errorDiv.style.fontSize = '12px';
        errorDiv.style.marginTop = '5px';
        errorDiv.textContent = message;
        element.parentNode.appendChild(errorDiv);
    }

    // Функция для получения CSRF токена
    function getCSRFToken() {
        let csrfToken = null;
        const csrfCookie = document.cookie.split(';').find(c => c.trim().startsWith('csrftoken='));
        if (csrfCookie) {
            csrfToken = csrfCookie.split('=')[1];
        }
        return csrfToken;
    }

    // Отправка формы через AJAX
    function submitFormViaAjax() {
        const submitBtn = document.querySelector('.btn-submit');
        const originalText = submitBtn.textContent;
        
        // Показываем индикатор загрузки
        submitBtn.disabled = true;
        submitBtn.textContent = 'Отправка...';

        // Создаем FormData объект
        const formData = new FormData(requestForm);

        // Создаем AJAX запрос
        const xhr = new XMLHttpRequest();
        
        // Настройка обработчиков событий
        xhr.onreadystatechange = function() {
            if (xhr.readyState === XMLHttpRequest.DONE) {
                if (xhr.status === 200) {
                    try {
                        const response = JSON.parse(xhr.responseText);
                        if (response.success) {
                            showMessage('Заявка успешно отправлена!', 'success');
                            requestForm.reset();
                        } else {
                            showMessage(response.error || 'Произошла ошибка при отправке заявки', 'error');
                        }
                    } catch (e) {
                        showMessage('Ошибка при обработке ответа от сервера', 'error');
                    }
                } else if (xhr.status === 400) {
                    try {
                        const response = JSON.parse(xhr.responseText);
                        if (response.errors) {
                            // Обработка ошибок валидации
                            handleValidationErrors(response.errors);
                        } else {
                            showMessage(response.error || 'Ошибка валидации данных', 'error');
                        }
                    } catch (e) {
                        showMessage('Ошибка валидации данных', 'error');
                    }
                } else {
                    showMessage('Произошла ошибка при отправке заявки. Статус: ' + xhr.status, 'error');
                }
                
                // Восстанавливаем кнопку
                submitBtn.disabled = false;
                submitBtn.textContent = originalText;
            }
        };

        xhr.onerror = function() {
            showMessage('Ошибка сети при отправке заявки', 'error');
            submitBtn.disabled = false;
            submitBtn.textContent = originalText;
        };

        // Отправляем запрос
        xhr.open('POST', '/api/request/create/', true); // Замените на ваш URL
        xhr.setRequestHeader('X-Requested-With', 'XMLHttpRequest');
        
        // Добавляем CSRF токен в заголовок
        const csrfToken = getCSRFToken();
        if (csrfToken) {
            xhr.setRequestHeader('X-CSRFToken', csrfToken);
        }
        
        xhr.send(formData);
    }

    // Обработка ошибок валидации с сервера
    function handleValidationErrors(errors) {
        // Удаляем предыдущие сообщения об ошибках
        document.querySelectorAll('.error-message').forEach(el => el.remove());
        document.querySelectorAll('.form-group').forEach(el => el.classList.remove('error'));

        // Показываем новые ошибки
        for (const field in errors) {
            const element = document.querySelector(`[name="${field}"]`);
            if (element) {
                showError(element, errors[field].join(', '));
            }
        }
    }

    // Показать сообщение пользователю
    function showMessage(message, type) {
        // Удаляем предыдущие сообщения
        const existingMessage = document.querySelector('.form-message');
        if (existingMessage) {
            existingMessage.remove();
        }

        const messageDiv = document.createElement('div');
        messageDiv.className = `form-message ${type}`;
        messageDiv.style.padding = '10px';
        messageDiv.style.margin = '10px 0';
        messageDiv.style.borderRadius = '4px';
        messageDiv.style.textAlign = 'center';
        messageDiv.style.fontWeight = 'bold';
        
        if (type === 'success') {
            messageDiv.style.backgroundColor = '#d4edda';
            messageDiv.style.color = '#155724';
            messageDiv.style.border = '1px solid #c3e6cb';
        } else {
            messageDiv.style.backgroundColor = '#f8d7da';
            messageDiv.style.color = '#721c24';
            messageDiv.style.border = '1px solid #f5c6cb';
        }
        
        messageDiv.textContent = message;
        
        // Вставляем сообщение перед формой
        requestForm.parentNode.insertBefore(messageDiv, requestForm);
        
        // Автоматически скрываем успешное сообщение через 5 секунд
        if (type === 'success') {
            setTimeout(() => {
                messageDiv.remove();
            }, 5000);
        }
    }

    // Дополнительно: Валидация в реальном времени
    const inputs = requestForm.querySelectorAll('input, textarea, select');
    inputs.forEach(input => {
        input.addEventListener('blur', function() {
            validateField(this);
        });
    });

    function validateField(field) {
        const value = field.value.trim();
        
        // Удаляем предыдущие сообщения об ошибках для этого поля
        const existingError = field.parentNode.querySelector('.error-message');
        if (existingError) {
            existingError.remove();
        }
        field.classList.remove('error');

        if (field.hasAttribute('required') && !value) {
            showError(field, 'Это поле обязательно для заполнения');
            return false;
        }

        if (field.type === 'email' && value && !isValidEmail(value)) {
            showError(field, 'Введите корректный email адрес');
            return false;
        }

        if (field.name === 'phone' && value && !isValidPhone(value)) {
            showError(field, 'Введите корректный номер телефона');
            return false;
        }

        return true;
    }
});