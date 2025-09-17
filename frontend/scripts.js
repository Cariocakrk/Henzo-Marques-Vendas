// Constants
const API_URL = 'http://localhost:8000';
const VALID_COUPONS = ['ALUNO10', 'MATERIAL20', 'VOLTA_AULAS'];

// State
let products = [];
const loadingStates = {
    LOADING: 'loading',
    ERROR: 'error',
    SUCCESS: 'success'
};
    {
        id: 1,
        name: "Caderno Universitário",
        description: "Caderno 10 matérias, capa dura",
        price: 25.90,
        stock: 50,
        category: "Material Escolar",
        image: "https://images.unsplash.com/photo-1517842645767-c639042777db?w=400&h=300&fit=crop"
    },
    {
        id: 2,
        name: "Mochila Escolar",
        description: "Mochila resistente com compartimento para notebook",
        price: 149.90,
        stock: 30,
        category: "Mochilas",
        image: "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&h=300&fit=crop"
    },
    {
        id: 3,
        name: "Kit Canetas Coloridas",
        description: "Conjunto com 12 canetas coloridas",
        price: 22.50,
        stock: 100,
        category: "Material Escolar",
        image: "https://images.unsplash.com/photo-1581682261688-087b1524aa87?w=400&h=300&fit=crop"
    },
    {
        id: 4,
        name: "Calculadora Científica",
        description: "Calculadora com funções científicas",
        price: 85.90,
        stock: 20,
        category: "Eletrônicos",
        image: "https://images.unsplash.com/photo-1618519764620-7403abdbdfe9?w=400&h=300&fit=crop"
    }
];

// Cart state
let cart = JSON.parse(localStorage.getItem('cart')) || [];
let products = mockProducts; // Using mock products for now

// DOM Elements
const productsGrid = document.getElementById('productsGrid');
const cartModal = document.getElementById('cartModal');
const cartButton = document.getElementById('cartButton');
const cartItems = document.getElementById('cartItems');
const cartTotal = document.getElementById('cartTotal');
const cartCount = document.getElementById('cartCount');
const couponInput = document.getElementById('couponCode');
const applyCouponButton = document.getElementById('applyCoupon');
const checkoutButton = document.getElementById('checkoutButton');
const closeModalButtons = document.querySelectorAll('.close-modal');

// Event Listeners
document.addEventListener('DOMContentLoaded', () => {
    loadProducts();
    updateCartCount();
});

cartButton.addEventListener('click', toggleCart);
applyCouponButton.addEventListener('click', applyCoupon);
checkoutButton.addEventListener('click', checkout);
closeModalButtons.forEach(button => {
    button.addEventListener('click', () => {
        cartModal.style.display = 'none';
    });
});

// Functions
// Temporarily using mock data instead of API
async function loadProducts() {
    try {
        showLoading();
        const response = await fetch(`${API_URL}/produtos`);
        if (!response.ok) {
            throw new Error('Erro ao carregar produtos');
        }
        products = await response.json();
        displayProducts();
        hideLoading();
    } catch (error) {
        console.error('Error loading products:', error);
        showError('Erro ao carregar produtos. Por favor, tente novamente.');
        hideLoading();
    }
}

function showLoading() {
    productsGrid.innerHTML = '<div class="loading">Carregando produtos...</div>';
}

function hideLoading() {
    const loading = document.querySelector('.loading');
    if (loading) {
        loading.remove();
    }
}

function showError(message) {
    productsGrid.innerHTML = `<div class="error">${message}</div>`;
}

function displayProducts() {
    productsGrid.innerHTML = products.map(product => `
        <div class="product-card">
            <img 
                src="${product.image}" 
                alt="${product.name}"
                class="product-image"
                loading="lazy"
            >
            <div class="product-info">
                <h3>${product.name}</h3>
                <p>${product.description || ''}</p>
                <p class="product-price">R$ ${product.price.toFixed(2)}</p>
                <p>Estoque: ${product.stock}</p>
            </div>
            <button 
                class="add-to-cart" 
                onclick="addToCart(${product.id})"
                ${product.stock === 0 ? 'disabled' : ''}
                aria-label="Adicionar ${product.name} ao carrinho"
            >
                ${product.stock === 0 ? 'Sem Estoque' : 'Adicionar ao Carrinho'}
            </button>
        </div>
    `).join('');
}

function addToCart(productId) {
    const product = products.find(p => p.id === productId);
    if (!product || product.stock === 0) return;

    const cartItem = cart.find(item => item.id === productId);
    if (cartItem) {
        if (cartItem.quantity < product.stock) {
            cartItem.quantity++;
        }
    } else {
        cart.push({ ...product, quantity: 1 });
    }

    localStorage.setItem('cart', JSON.stringify(cart));
    updateCartCount();
}

function updateCartCount() {
    const count = cart.reduce((sum, item) => sum + item.quantity, 0);
    cartCount.textContent = count;
}

function toggleCart() {
    cartModal.style.display = cartModal.style.display === 'none' ? 'block' : 'none';
    if (cartModal.style.display === 'block') {
        displayCart();
    }
}

function displayCart() {
    cartItems.innerHTML = cart.map(item => `
        <div class="cart-item">
            <span>${item.name} x ${item.quantity}</span>
            <span>R$ ${(item.price * item.quantity).toFixed(2)}</span>
            <button 
                onclick="removeFromCart(${item.id})"
                aria-label="Remover ${item.name} do carrinho"
            >
                ❌
            </button>
        </div>
    `).join('');
    
    updateCartTotal();
}

function removeFromCart(productId) {
    cart = cart.filter(item => item.id !== productId);
    localStorage.setItem('cart', JSON.stringify(cart));
    displayCart();
    updateCartCount();
}

function updateCartTotal() {
    let total = cart.reduce((sum, item) => sum + (item.price * item.quantity), 0);
    
    if (couponInput.value === COUPON_CODE) {
        total = total * (1 - COUPON_DISCOUNT);
    }
    
    cartTotal.textContent = total.toFixed(2);
}

async function applyCoupon() {
    const couponCode = couponInput.value.trim().toUpperCase();
    if (!couponCode) {
        alert('Por favor, insira um código de cupom');
        return;
    }

    try {
        const response = await fetch(`${API_URL}/cupons/validar/${couponCode}`);
        const data = await response.json();

        if (data.valid) {
            updateCartTotal();
            alert(`Cupom aplicado com sucesso! Desconto de ${data.discount}%`);
        } else {
            alert('Cupom inválido!');
            couponInput.value = '';
        }
    } catch (error) {
        console.error('Erro ao validar cupom:', error);
        alert('Erro ao validar cupom. Por favor, tente novamente.');
    }
}

async function checkout() {
    if (cart.length === 0) {
        alert('Carrinho vazio!');
        return;
    }

    try {
        const items = cart.map(item => ({
            product_id: item.id,
            quantity: item.quantity
        }));

        const response = await fetch(`${API_URL}/carrinho/confirmar`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                items: items,
                coupon: couponInput.value.trim() || null
            }),
        });

        const data = await response.json();

        if (response.ok) {
            alert(`Pedido realizado com sucesso!\nTotal: R$ ${data.total.toFixed(2)}\nDesconto aplicado: R$ ${data.discount_applied.toFixed(2)}`);
            cart = [];
            localStorage.removeItem('cart');
            cartModal.style.display = 'none';
            updateCartCount();
            await loadProducts(); // Reload products to update stock
        } else {
            alert(data.detail || 'Erro ao processar pedido');
        }
    } catch (error) {
        console.error('Error processing order:', error);
        alert('Erro ao processar pedido. Por favor, tente novamente.');
    }
}
