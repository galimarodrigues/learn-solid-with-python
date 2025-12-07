# 🔥 SOLID Payments — Educational Project

This repository demonstrates, in a practical and didactic way, ALL SOLID principles using a simple payment and notification system in pure Python (no frameworks). The project includes both correct and intentionally wrong (violation) examples to facilitate learning.

---

## 📚 What is SOLID?

**SOLID** is an acronym for five fundamental object-oriented design principles that make code more readable, flexible, and maintainable:

| Principle | Name | Description |
|-----------|------|-------------|
| SRP | Single Responsibility Principle | A class should have only one responsibility. |
| OCP | Open/Closed Principle | Entities should be open for extension, but closed for modification. |
| LSP | Liskov Substitution Principle | Subtypes must be substitutable for their base types without breaking the system. |
| ISP | Interface Segregation Principle | Prefer small, specific interfaces over large, general ones. |
| DIP | Dependency Inversion Principle | Depend on abstractions, not on concrete implementations. |

---

## 🏗️ Project Structure

```
payment/         # Payment methods (Pix, Credit Card, Boleto)
notifications/   # Notifiers (Email, SMS)
processor/       # Payment processor (dependency injection)
examples/        # Demonstrative executions
violations/      # Examples that violate SOLID principles
```

---

## 🧑‍💻 SOLID Principles in Practice

Below you will find a summary of how each SOLID principle is applied and violated in this project. Each code file contains comments explaining the application or violation.

| Principle | Where Applied | Where Violated |
|-----------|--------------|---------------|
| SRP | `EmailNotifier`, `PixPayment`, etc. | `violations/srp_violation.py` |
| OCP | `PaymentMethod`, `Notifier`, `PaymentProcessor` | `violations/ocp_violation.py` |
| LSP | All payment classes | `violations/lsp_violation.py` |
| ISP | `PaymentMethod`, `Notifier` | `violations/isp_violation.py` |
| DIP | `PaymentProcessor` | `violations/dip_violation.py` |

---

### 1. SRP – Single Responsibility Principle
- **Definition:** Each class should have only one responsibility.
- **In the project:**
  - Each class does only ONE thing (e.g., `EmailNotifier` only sends emails, `PixPayment` only processes Pix payments).
- **Correct example:**
  ```python
  class EmailNotifier(Notifier):
      def send(self, message: str) -> None:
          print(f"[EMAIL] Sending email: {message}")
  ```
- **Violation:**
  [`violations/srp_violation.py`](violations/srp_violation.py) — Combines validation, payment, and notification in one class.

### 2. OCP – Open/Closed Principle
- **Definition:** Code should be open for extension, but closed for modification.
- **In the project:**
  - New payment methods can be added without changing the processor.
- **Correct example:**
  - Just create a new class that implements `PaymentMethod`.
- **Violation:**
  [`violations/ocp_violation.py`](violations/ocp_violation.py) — Requires editing the processor for each new payment type.

### 3. LSP – Liskov Substitution Principle
- **Definition:** Subtypes must be substitutable for their base types without breaking the system.
- **In the project:**
  - All payment classes correctly substitute `PaymentMethod`.
- **Correct example:**
  ```python
  class PixPayment(PaymentMethod):
      def pay(self, amount: Decimal) -> None:
          print(f"[PIX] Paying ${amount:.2f} via Pix key...")
  ```
- **Violation:**
  [`violations/lsp_violation.py`](violations/lsp_violation.py) — A subclass raises an exception instead of processing a payment.

### 4. ISP – Interface Segregation Principle
- **Definition:** Prefer small, specific interfaces.
- **In the project:**
  - Interfaces `PaymentMethod` and `Notifier` are simple and direct.
- **Correct example:**
  ```python
  class Notifier(ABC):
      @abstractmethod
      def send(self, message: str) -> None:
          pass
  ```
- **Violation:**
  [`violations/isp_violation.py`](violations/isp_violation.py) — Forces implementations to define unused methods.

### 5. DIP – Dependency Inversion Principle
- **Definition:** Depend on abstractions, not on concrete implementations.
- **In the project:**
  - `PaymentProcessor` receives abstractions (`PaymentMethod`, `Notifier`) in the constructor.
- **Correct example:**
  ```python
  class PaymentProcessor:
      def __init__(self, payment_method: PaymentMethod, notifier: Notifier):
          self.payment_method = payment_method
          self.notifier = notifier
  ```
- **Violation:**
  [`violations/dip_violation.py`](violations/dip_violation.py) — Depends directly on a concrete class.

---

## ▶ How to Run the Examples

1. **Payments:**
   ```sh
   python examples/demo_payment.py
   ```
2. **Notifications:**
   ```sh
   python examples/demo_notifications.py
   ```

---

## ⭐ Purpose

This project was created for educational and documentation purposes, serving as a practical guide to learn and teach SOLID in a simple, clear, and objective way.

---

## 🤝 Contributions

This project is open for contributions! Feel free to open issues, suggest improvements, or submit pull requests. All collaboration is welcome to make this material even more educational and complete.

---

## 💡 Extra Resources
- [Wikipedia: SOLID](https://en.wikipedia.org/wiki/SOLID)

---
