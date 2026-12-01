import React, { useContext, useEffect, useState } from "react";
import styles from "../styles/Login.module.css";
import picture from "../assets/Login.svg";
import { validate } from "./validate";
import { Link, useNavigate } from "react-router-dom";
import { loginUser } from "../services/api";
import { UserContext } from "../contexts/UserContextProvider";

const Login = () => {
  const [data, setData] = useState({
    email: "",
    password: "",
  });
  const [error, setError] = useState({});
  const [focus, setFocus] = useState({});
  const [loading, setLoading] = useState(false);

  const { setUser } = useContext(UserContext);
  const navigate = useNavigate();

  useEffect(() => {
    setError(validate("Login", data));
  }, [data, focus]);

  const changeHandler = (event) => {
    setData({ ...data, [event.target.name]: event.target.value });
  };

  const focusHandler = (event) => {
    setFocus({ ...focus, [event.target.name]: true });
  };

  const submitHandler = async (event) => {
    event.preventDefault();
    if (!Object.keys(error).length) {
      setLoading(true);
      try {
        const res = await loginUser({
          email: data.email,
          password: data.password,
        });

        localStorage.setItem("token", res.token);
        localStorage.setItem("user", JSON.stringify(res.user));
        setUser(res.user);

        alert("ورود با موفقیت انجام شد!");
        setLoading(false);
        navigate("/home");
      } catch (err) {
        console.error("Error logging in:", err);
        const msg =
          err.response?.data?.detail ||
          "ایمیل یا رمز عبور اشتباه است. دوباره تلاش کنید.";
        alert(msg);
        setLoading(false);
      }
    } else {
      setFocus({
        email: true,
        password: true,
      });
    }
  };

  return (
    <div className={styles.container}>
      <div className={styles.MainWrapper}>
        <div className={styles.leftSide}>
          <img src={picture} alt="Login" />
          <div className={styles.leftSideBg}></div>
        </div>

        <div className={styles.RightSide}>
          <form className={styles.form} onSubmit={submitHandler}>
            <h1>ورود به حساب کاربری</h1>
            <div className={styles.inputContainer}>
              <label>ایمیل</label>
              <input
                type="text"
                name="email"
                value={data.email}
                onChange={changeHandler}
                onFocus={focusHandler}
              />
              {error.email && focus.email && (
                <span className={styles.errorSpan}>{error.email}</span>
              )}
            </div>
            <div className={styles.inputContainer}>
              <label>پسورد</label>
              <input
                type="password"
                name="password"
                value={data.password}
                onChange={changeHandler}
                onFocus={focusHandler}
              />
              {error.password && focus.password && (
                <span className={styles.errorSpan}>{error.password}</span>
              )}
            </div>
            <div className={styles.formbuttons}>
              <button className={styles.submitbutton} disabled={loading}>
                {loading ? "در حال ورود..." : "ورود"}
              </button>
              <Link to="/Signup">ثبت نام</Link>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
};

export default Login;
