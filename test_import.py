# test_import.py
try:
    from core.payment import PaymentSystem
    print("* УСПЕШНО: from core.payment import PaymentSystem")
    payment = PaymentSystem()
    print("* УСПЕШНО: создан экземпляр PaymentSystem")
    print("Доступ:", payment.check_access())
except Exception as e:
    print(f"* ОШИБКА: {e}")