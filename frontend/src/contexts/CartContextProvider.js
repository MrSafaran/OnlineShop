import React, { createContext, useEffect, useReducer } from "react";

const defaultState = {
  selectedItems: [],
  itemsCounter: 0,
  total: 0,
  checkout: false,
};

const loadInitialState = () => {
  try {
    const saved = localStorage.getItem("cart_state");
    if (saved) {
      return { ...defaultState, ...JSON.parse(saved), checkout: false };
    }
  } catch {
    // ignore storage errors
  }
  return defaultState;
};

const sumItems = (items) => {
  const itemsCounter = items.reduce((total, product) => total + product.quantity, 0);
  const total = items.reduce(
    (total, product) => total + product.price * product.quantity,
    0
  );
  return { itemsCounter, total };
};

const cartReducer = (state, action) => {
  switch (action.type) {
    case "ADD_ITEM": {
      const exists = state.selectedItems.find((item) => item.id === action.payload.id);
      const nextItems = exists
        ? state.selectedItems
        : [...state.selectedItems, { ...action.payload, quantity: 1 }];
      return {
        ...state,
        selectedItems: nextItems,
        ...sumItems(nextItems),
        checkout: false,
      };
    }

    case "REMOVE_ITEM": {
      const newSelectedItems = state.selectedItems.filter(
        (item) => item.id !== action.payload.id
      );
      return {
        ...state,
        selectedItems: newSelectedItems,
        ...sumItems(newSelectedItems),
      };
    }

    case "INCREASE": {
      const nextItems = state.selectedItems.map((item) =>
        item.id === action.payload.id
          ? { ...item, quantity: item.quantity + 1 }
          : item
      );
      return {
        ...state,
        selectedItems: nextItems,
        ...sumItems(nextItems),
      };
    }

    case "DECREASE": {
      const nextItems = state.selectedItems.map((item) =>
        item.id === action.payload.id
          ? { ...item, quantity: item.quantity - 1 }
          : item
      );
      return {
        ...state,
        selectedItems: nextItems,
        ...sumItems(nextItems),
      };
    }

    case "CHECKOUT":
      return {
        selectedItems: [],
        itemsCounter: 0,
        total: 0,
        checkout: true,
      };

    case "CLEAR":
      return {
        selectedItems: [],
        itemsCounter: 0,
        total: 0,
        checkout: false,
      };

    default:
      return state;
  }
};

export const CartContext = createContext();

const CartContextProvider = (props) => {
  const [state, dispatch] = useReducer(cartReducer, undefined, loadInitialState);

  useEffect(() => {
    try {
      localStorage.setItem(
        "cart_state",
        JSON.stringify({
          selectedItems: state.selectedItems,
          itemsCounter: state.itemsCounter,
          total: state.total,
        })
      );
    } catch {
      // ignore storage errors
    }
  }, [state.selectedItems, state.itemsCounter, state.total]);

  return (
    <CartContext.Provider value={{ state, dispatch }}>
      {props.children}
    </CartContext.Provider>
  );
};

export default CartContextProvider;
