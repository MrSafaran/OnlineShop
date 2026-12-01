import React, { useContext, useState } from "react";
import { Link } from "react-router-dom";
import styles from "../styles/Shopcart.module.css";

import Cart from "./shared/Cart";
import Navbar from "./Navbar";
import Footer from "./Footer";
import { CartContext } from "../contexts/CartContextProvider";
import { createOrder } from "../services/api";

const Shopcart = () => {
  const { state, dispatch } = useContext(CartContext);
  const [loading, setLoading] = useState(false);
  const [orderId, setOrderId] = useState(null);

  const handleCheckout = async () => {
    if (!state.selectedItems.length || loading) return;
    setLoading(true);
    try {
      const created = await createOrder(state.selectedItems);
      setOrderId(created.id);
      dispatch({ type: "CHECKOUT" });
    } catch (err) {
      console.error("Checkout error:", err);
      alert("خطا در ثبت سفارش. لطفاً دوباره تلاش کنید.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <Navbar />
      <div className={styles.container}>
        {state.itemsCounter > 0 && (
          <div className={styles.cartContainer}>
            {state.selectedItems.map((item) => (
              <Cart key={item.id} data={item} />
            ))}
          </div>
        )}
        {state.itemsCounter > 0 && (
          <div className={styles.payments}>
            <h2>صورتحساب خرید</h2>
            <p>
              <span> مجموع کالا ها: </span>
              {state.itemsCounter}
            </p>
            <p>
              <span>مجموع پرداختی: </span> {state.total}
            </p>
            <div className={styles.buttonContainer}>
              <button
                className={styles.clear}
                onClick={handleCheckout}
                disabled={loading}
              >
                {loading ? "در حال ثبت..." : "پرداخت"}
              </button>
              <button
                className={styles.checkout}
                onClick={() => dispatch({ type: "CLEAR" })}
                disabled={loading}
              >
                حذف
              </button>
            </div>
          </div>
        )}

        {state.checkout && (
          <div className={styles.complete}>
            <h3>
              پرداخت با موفقیت انجام شد!
              {orderId ? ` (شماره سفارش: #${orderId})` : ""}
            </h3>
            <Link to="/products">خرید مجدد!</Link>
          </div>
        )}

        {!state.checkout && !(state.itemsCounter > 0) && (
          <div className={styles.complete}>
            <h3>خرید از فروشگاه؟</h3>
            <Link to="/products">مشاهده محصولات</Link>
          </div>
        )}
      </div>
      <Footer />
    </>
  );
};

export default Shopcart;
