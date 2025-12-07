# 🔥 SOLID Payments — Projeto Educacional

Este repositório demonstra, de forma prática e didática, TODOS os princípios **SOLID** usando um sistema simples de pagamentos e notificações em Python puro (sem frameworks). O projeto inclui exemplos corretos e propositalmente errados (violações) para facilitar o aprendizado.

---

## 📚 O que é SOLID?

**SOLID** é um acrônimo para cinco princípios fundamentais do design orientado a objetos, que tornam o código mais legível, flexível e fácil de manter:

| Princípio | Nome | Descrição |
|-----------|------|-----------|
| SRP | Single Responsibility Principle | Uma classe deve ter apenas uma responsabilidade. |
| OCP | Open/Closed Principle | Entidades devem ser abertas para extensão, mas fechadas para modificação. |
| LSP | Liskov Substitution Principle | Subtipos devem poder substituir seus tipos base sem quebrar o sistema. |
| ISP | Interface Segregation Principle | Prefira interfaces pequenas e específicas a interfaces grandes e genéricas. |
| DIP | Dependency Inversion Principle | Dependa de abstrações, não de implementações concretas. |

---

## 🏗️ Estrutura do Projeto

```
payment/         # Métodos de pagamento (Pix, Cartão, Boleto)
notifications/   # Notificadores (Email, SMS)
processor/       # Processador de pagamentos (injeção de dependências)
examples/        # Execuções demonstrativas
violations/      # Exemplos que violam princípios SOLID
```

---

## 👨‍💻 Princípios SOLID na Prática

Abaixo um resumo de como cada princípio SOLID é aplicado e violado neste projeto. Cada arquivo de código contém comentários explicativos sobre a aplicação ou violação.

| Princípio | Onde é aplicado | Onde é violado |
|-----------|----------------|---------------|
| SRP | `EmailNotifier`, `PixPayment`, etc. | `violations/srp_violation.py` |
| OCP | `PaymentMethod`, `Notifier`, `PaymentProcessor` | `violations/ocp_violation.py` |
| LSP | Todas as classes de pagamento | `violations/lsp_violation.py` |
| ISP | `PaymentMethod`, `Notifier` | `violations/isp_violation.py` |
| DIP | `PaymentProcessor` | `violations/dip_violation.py` |

---

### 1. SRP – Single Responsibility Principle
- **Definição:** Cada classe deve ter apenas uma responsabilidade.
- **No projeto:**
  - Cada classe faz apenas UMA coisa (ex: `EmailNotifier` só envia email, `PixPayment` só processa Pix).
- **Exemplo correto:**
  ```python
  class EmailNotifier(Notifier):
      def send(self, message: str) -> None:
          print(f"[EMAIL] Enviando email: {message}")
  ```
- **Violação:**
  [`violations/srp_violation.py`](violations/srp_violation.py) — Combina validação, pagamento e notificação em uma única classe.

### 2. OCP – Open/Closed Principle
- **Definição:** O código deve ser aberto para extensão, mas fechado para modificação.
- **No projeto:**
  - Novos métodos de pagamento podem ser adicionados sem alterar o processador.
- **Exemplo correto:**
  - Basta criar uma nova classe que implementa `PaymentMethod`.
- **Violação:**
  [`violations/ocp_violation.py`](violations/ocp_violation.py) — Exige editar o processador para cada novo tipo de pagamento.

### 3. LSP – Liskov Substitution Principle
- **Definição:** Subtipos devem poder substituir seus tipos base sem quebrar o sistema.
- **No projeto:**
  - Todas as classes de pagamento substituem `PaymentMethod` corretamente.
- **Exemplo correto:**
  ```python
  class PixPayment(PaymentMethod):
      def pay(self, amount: Decimal) -> None:
          print(f"[PIX] Pagando R${amount:.2f} via chave Pix...")
  ```
- **Violação:**
  [`violations/lsp_violation.py`](violations/lsp_violation.py) — Uma subclasse lança exceção ao invés de processar o pagamento.

### 4. ISP – Interface Segregation Principle
- **Definição:** Prefira interfaces pequenas e específicas.
- **No projeto:**
  - Interfaces `PaymentMethod` e `Notifier` são simples e diretas.
- **Exemplo correto:**
  ```python
  class Notifier(ABC):
      @abstractmethod
      def send(self, message: str) -> None:
          pass
  ```
- **Violação:**
  [`violations/isp_violation.py`](violations/isp_violation.py) — Força implementações a definir métodos não utilizados.

### 5. DIP – Dependency Inversion Principle
- **Definição:** Dependa de abstrações, não de implementações concretas.
- **No projeto:**
  - `PaymentProcessor` recebe abstrações (`PaymentMethod`, `Notifier`) no construtor.
- **Exemplo correto:**
  ```python
  class PaymentProcessor:
      def __init__(self, payment_method: PaymentMethod, notifier: Notifier):
          self.payment_method = payment_method
          self.notifier = notifier
  ```
- **Violação:**
  [`violations/dip_violation.py`](violations/dip_violation.py) — Depende diretamente de uma classe concreta.

---

## ▶ Como Executar os Exemplos

1. **Pagamentos:**
   ```sh
   python examples/demo_payment.py
   ```
2. **Notificações:**
   ```sh
   python examples/demo_notifications.py
   ```

---

## ⭐ Objetivo

Este projeto foi criado para fins educativos e documentação, servindo como um guia prático para aprender e ensinar SOLID de forma simples, clara e objetiva.

---

## 🤝 Contribuições

Este projeto é aberto para contribuições! Sinta-se à vontade para abrir issues, sugerir melhorias ou enviar pull requests. Toda colaboração é bem-vinda para tornar este material ainda mais didático e completo.

---

## 💡 Recursos Extras
- [Wikipedia: SOLID](https://en.wikipedia.org/wiki/SOLID)

---
