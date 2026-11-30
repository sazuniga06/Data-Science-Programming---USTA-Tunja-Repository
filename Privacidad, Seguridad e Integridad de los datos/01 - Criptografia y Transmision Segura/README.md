# Módulo 01: Criptografía y Transmisión Segura 🔑

<p align="center">
  <img src="https://img.shields.io/badge/Discipline-Privacidad%20y%20Seguridad-0891b2?style=for-the-badge&logo=letsencrypt&logoColor=white" alt="Privacidad y Seguridad"/>
  <img src="https://img.shields.io/badge/Topics-Criptograf%C3%ADa%20y%20Transmisi%C3%B3n%20Segura-0ea5e9?style=for-the-badge" alt="Criptografía y Transmisión Segura"/>
  <img src="https://img.shields.io/badge/Course-Privacidad-6366f1?style=for-the-badge" alt="Privacidad"/>
  <img src="https://img.shields.io/badge/Institution-USTA%20Tunja-1e3a8a?style=for-the-badge" alt="USTA Tunja"/>
</p>

Bienvenido al **Módulo 01** de la asignatura **Privacidad, Seguridad e Integridad de los Datos** de la *Especialización en Ciencia de Datos* de la **Universidad Santo Tomás — Seccional Tunja**.

---

## 🧭 ¿De qué trata este módulo?

Unidad 1 del syllabus: Cifrado simétrico y asimétrico, *hashing*, firmas, TLS, homomórfica y computación multiparte. Responde cómo la **criptografía** y **SSL/TLS** protegen los datos en reposo, en tránsito y en uso.

> 🛑 **Principio de seguridad:** los datos son sintéticos, los «ataques» son simulaciones defensivas y las piezas criptográficas «desde cero» son **didácticas**: nunca se usan en producción.

> 🛠️ **Ponlo en práctica:** cada cuaderno incluye una sección **«🛠️ Práctica»** con solución guiada desplegable. Inténtalo primero.

---

## 📚 Estructura Curricular del Módulo

### 🎓 1. Cuadernos Académicos Estándar:
1. [**00_Cifrado_Hashing_y_Firmas_Digitales.ipynb**](00_Cifrado_Hashing_y_Firmas_Digitales.ipynb): AES-GCM, riesgo de repetir el *nonce*, esquema híbrido RSA-OAEP, SHA-256, HMAC, Ed25519 y nota poscuántica.
2. [**01_TLS_Cifrado_Homomorfico_y_Computacion_Multiparte.ipynb**](01_TLS_Cifrado_Homomorfico_y_Computacion_Multiparte.ipynb): Saludo TLS 1.3 real en memoria, errores de certificado, Paillier y reparto de secretos (**didácticos**).

### 📝 2. Taller Práctico Evaluativo (*Hands-On*):
* [**01_Criptografia_Hands_On.ipynb**](../homeworks/01_Criptografia_Hands_On.ipynb): Cifrado ligado al registro, firmas y suma sin revelar.

### 🧸 3. Ruta Didáctica: Para Dummies:
Ubicada en [`Para Dummies/`](Para%20Dummies/). Analogías cotidianas y sin fórmulas; solo biblioteca estándar:
1. [**00_Candados_y_Sellos_Dummies.ipynb**](Para%20Dummies/00_Candados_y_Sellos_Dummies.ipynb)
2. [**01_Secretos_Compartidos_Dummies.ipynb**](Para%20Dummies/01_Secretos_Compartidos_Dummies.ipynb)

---

## ⚙️ Requisitos

`cryptography` y la biblioteca estándar (`hashlib`, `hmac`, `secrets`, `ssl`). Sin descargas ni conexión a internet; todos los datos se generan en el cuaderno.

---

<div align="center">
  <p style="font-size: 0.9em; color: #64748b;">
    © 2026 <b>Universidad Santo Tomás — Seccional Tunja</b><br>
    <i>Especialización en Ciencia de Datos | Asignatura: Privacidad, Seguridad e Integridad de los Datos</i>
  </p>
</div>
