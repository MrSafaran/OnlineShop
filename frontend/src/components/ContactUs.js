import React, { useState } from "react";
import styles from "../styles/ContactUs.module.css";
import Navbar from "./Navbar";
import Footer from "./Footer";
import { sendContactMessage } from "../services/api";

const ContactUs = () => {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    message: "",
  });
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!formData.name.trim() || !formData.email.trim() || !formData.message.trim()) {
      alert("لطفاً تمام فیلدها را پر کنید.");
      return;
    }

    setLoading(true);
    try {
      await sendContactMessage(formData);
      alert("پیام شما با موفقیت ثبت شد!");
      setFormData({ name: "", email: "", message: "" });
    } catch (err) {
      console.error("Contact form error:", err);
      alert("خطا در ارسال پیام. لطفاً ایمیل معتبر وارد کرده و دوباره تلاش کنید.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <Navbar />
      <div className={styles.contactUsContainer}>
        <h1>تماس با ما</h1>
        <p>
          اگر سوالی دارید یا نیاز به کمک دارید، لطفاً با ما تماس بگیرید. ما اینجا هستیم تا به شما کمک کنیم!
        </p>
        <div className={styles.contactDetails}>
          <h2>اطلاعات تماس</h2>
          <ul>
            <li>
              <strong>ایمیل:</strong> info@hilyland.com
            </li>
            <li>
              <strong>تلفن:</strong> 1234-567-890
            </li>
            <li>
              <strong>آدرس:</strong> تهران، خیابان ولیعصر، پلاک ۱۰۲
            </li>
          </ul>
        </div>
        <div className={styles.contactForm}>
          <h2>فرم تماس</h2>
          <form onSubmit={handleSubmit}>
            <div className={styles.formGroup}>
              <label htmlFor="name">نام:</label>
              <input
                type="text"
                id="name"
                name="name"
                value={formData.name}
                onChange={handleChange}
                required
              />
            </div>
            <div className={styles.formGroup}>
              <label htmlFor="email">ایمیل:</label>
              <input
                type="email"
                id="email"
                name="email"
                value={formData.email}
                onChange={handleChange}
                required
              />
            </div>
            <div className={styles.formGroup}>
              <label htmlFor="message">پیام:</label>
              <textarea
                id="message"
                name="message"
                value={formData.message}
                onChange={handleChange}
                required
              ></textarea>
            </div>
            <button type="submit" className={styles.submitButton} disabled={loading}>
              {loading ? "در حال ارسال..." : "ارسال"}
            </button>
          </form>
        </div>
      </div>
      <Footer />
    </>
  );
};

export default ContactUs;
