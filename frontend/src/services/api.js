import axios from "axios";

const API_BASE_URL = process.env.REACT_APP_API_URL || "http://127.0.0.1:8000/api";

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) {
    config.headers.Authorization = `Token ${token}`;
  }
  return config;
});

const getProducts = async () => {
  const response = await apiClient.get("/products/");
  return response.data;
};

const signupUser = async ({ username, email, password }) => {
  const response = await apiClient.post("/auth/signup/", {
    username,
    email,
    password,
  });
  return response.data;
};

const loginUser = async ({ email, password }) => {
  const response = await apiClient.post("/auth/login/", {
    email,
    password,
  });
  return response.data;
};

const createOrder = async (items) => {
  const payload = {
    items: items.map((item) => ({
      product_id: item.id,
      quantity: item.quantity,
    })),
  };
  const response = await apiClient.post("/orders/", payload);
  return response.data;
};

const sendContactMessage = async ({ name, email, message }) => {
  const response = await apiClient.post("/contact/", {
    name,
    email,
    message,
  });
  return response.data;
};

const subscribeNewsletter = async (email) => {
  const response = await apiClient.post("/newsletter/", { email });
  return response.data;
};

export {
  getProducts,
  signupUser,
  loginUser,
  createOrder,
  sendContactMessage,
  subscribeNewsletter,
};
