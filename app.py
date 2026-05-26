from flask import Flask, render_template_string

app = Flask(__name__)

# Aapka poora HTML, CSS aur Animation code ek single variable me
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Velvet Crust | Premium Dining (Python)</title>
    
    <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
    
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css"/>
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400..900;1,400..900&family=Poppins:wght@300;400;600&display=swap" rel="stylesheet">

    <style>
        body { font-family: 'Poppins', sans-serif; scroll-behavior: smooth; }
        .heading-font { font-family: 'Playfair Display', serif; }
        .menu-card { transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1); }
        .menu-card:hover {
            transform: translateY(-10px);
            box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
        }
    </style>
</head>
<body class="bg-amber-50/30 text-zinc-800 overflow-x-hidden">

    <nav class="fixed w-full z-50 bg-white/80 backdrop-blur-md shadow-sm border-b border-amber-100 animate__animated animate__fadeInDown">
        <div class="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">
            <a href="#" class="heading-font text-2xl font-black tracking-wide text-amber-800">Velvet Crust.</a>
            <div class="hidden md:flex space-x-8 font-medium text-sm tracking-wider uppercase text-zinc-600">
                <a href="#home" class="hover:text-amber-700 transition">Home</a>
                <a href="#menu" class="hover:text-amber-700 transition">Our Menu</a>
                <a href="#about" class="hover:text-amber-700 transition">About Us</a>
                <a href="#contact" class="hover:text-amber-700 transition">Contact</a>
            </div>
            <a href="#menu" class="bg-amber-800 hover:bg-amber-900 text-white px-5 py-2.5 rounded-full text-sm font-semibold shadow-md transition duration-300">
                Book a Table
            </a>
        </div>
    </nav>

    <section id="home" class="min-h-screen flex items-center bg-gradient-to-br from-amber-50 via-orange-50/50 to-white pt-20">
        <div class="max-w-7xl mx-auto px-6 grid md:grid-cols-2 gap-12 items-center w-full">
            <div class="space-y-6 animate__animated animate__fadeInLeft">
                <span class="text-amber-700 font-semibold tracking-widest uppercase text-xs bg-amber-100 px-3 py-1.5 rounded-full">
                    ✨ Crafting Culinary Memories
                </span>
                <h1 class="heading-font text-5xl md:text-7xl font-bold text-zinc-950 leading-tight">
                    Where Flavor Meets <span class="italic text-amber-800">Perfection.</span>
                </h1>
                <p class="text-zinc-600 text-lg max-w-md leading-relaxed">
                    Experience an exquisite blend of local ingredients, passionate cooking, and an atmosphere designed to make every meal unforgettable.
                </p>
                <div class="flex space-x-4 pt-2">
                    <a href="#menu" class="bg-amber-800 hover:bg-amber-900 text-white px-8 py-4 rounded-xl font-medium shadow-lg transition duration-300">
                        Explore Menu
                    </a>
                    <a href="#about" class="border border-zinc-300 hover:border-zinc-900 px-8 py-4 rounded-xl font-medium transition duration-300">
                        Our Story
                    </a>
                </div>
            </div>

            <div class="relative flex justify-center items-center animate__animated animate__fadeInRight">
                <div class="absolute w-72 h-72 bg-amber-200/50 rounded-full filter blur-3xl -z-10 animate-pulse"></div>
                <img src="https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&q=80&w=600" 
                     alt="Signature Dish" 
                     class="rounded-[2.5rem] shadow-2xl border-4 border-white transform rotate-3 hover:rotate-0 transition duration-500 max-w-full h-auto object-cover">
            </div>
        </div>
    </section>

    <section id="menu" class="py-24 max-w-7xl mx-auto px-6">
        <div class="text-center max-w-xl mx-auto mb-16 space-y-3">
            <h2 class="heading-font text-4xl font-bold text-zinc-950">Our Signature Dishes</h2>
            <div class="h-1 w-20 bg-amber-700 mx-auto rounded-full"></div>
        </div>

        <div class="grid md:grid-cols-3 gap-8">
            <div class="menu-card bg-white p-5 rounded-3xl border border-zinc-100 shadow-sm">
                <img src="https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&q=80&w=500" class="w-full h-56 object-cover rounded-2xl mb-5">
                <div class="flex justify-between items-start mb-2">
                    <h3 class="font-bold text-xl text-zinc-900">Truffle Mushroom Pizza</h3>
                    <span class="text-amber-800 font-semibold text-lg">$24</span>
                </div>
                <p class="text-zinc-500 text-sm mb-4">Fresh truffles, wild mushrooms, mozzarella, and a drizzle of rich truffle oil.</p>
                <button onclick="addedToCart('Truffle Mushroom Pizza')" class="w-full py-2.5 bg-zinc-50 hover:bg-amber-800 hover:text-white font-medium rounded-xl text-sm transition-all">Order Now</button>
            </div>

            <div class="menu-card bg-white p-5 rounded-3xl border border-zinc-100 shadow-sm">
                <img src="https://images.unsplash.com/photo-1544025162-d76694265947?auto=format&fit=crop&q=80&w=500" class="w-full h-56 object-cover rounded-2xl mb-5">
                <div class="flex justify-between items-start mb-2">
                    <h3 class="font-bold text-xl text-zinc-900">Smoked Garlic Salmon</h3>
                    <span class="text-amber-800 font-semibold text-lg">$32</span>
                </div>
                <p class="text-zinc-500 text-sm mb-4">Pan-seared Atlantic salmon served with asparagus and creamy garlic mash.</p>
                <button onclick="addedToCart('Smoked Garlic Salmon')" class="w-full py-2.5 bg-zinc-50 hover:bg-amber-800 hover:text-white font-medium rounded-xl text-sm transition-all">Order Now</button>
            </div>

            <div class="menu-card bg-white p-5 rounded-3xl border border-zinc-100 shadow-sm">
                <img src="https://images.unsplash.com/photo-1551024601-bec78aea704b?auto=format&fit=crop&q=80&w=500" class="w-full h-56 object-cover rounded-2xl mb-5">
                <div class="flex justify-between items-start mb-2">
                    <h3 class="font-bold text-xl text-zinc-900">Glazed Berry Waffles</h3>
                    <span class="text-amber-800 font-semibold text-lg">$16</span>
                </div>
                <p class="text-zinc-500 text-sm mb-4">Fluffy classic waffles topped with fresh organic berries and maple syrup.</p>
                <button onclick="addedToCart('Glazed Berry Waffles')" class="w-full py-2.5 bg-zinc-50 hover:bg-amber-800 hover:text-white font-medium rounded-xl text-sm transition-all">Order Now</button>
            </div>
        </div>
    </section>

    <div id="toast" class="fixed bottom-5 right-5 bg-zinc-900 text-white px-6 py-3.5 rounded-xl shadow-2xl hidden items-center space-x-3 z-50 animate__animated animate__fadeInUp">
        <span class="text-emerald-400">✔️</span>
        <span id="toast-msg" class="text-sm font-medium">Item added!</span>
    </div>

    <footer id="contact" class="bg-white border-t border-zinc-100 py-12 text-center text-zinc-500 text-sm">
        <p class="heading-font text-lg font-bold text-amber-800 mb-2">Velvet Crust.</p>
        <p>Contact: info@velvetcrust.com | Powered by Python Flask</p>
    </footer>

    <script>
        function addedToCart(itemName) {
            const toast = document.getElementById('toast');
            const msg = document.getElementById('toast-msg');
            msg.innerText = `${itemName} Python backend order received!`;
            toast.style.display = 'flex';
            setTimeout(() => {
                toast.style.display = 'none';
            }, 3000);
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    # Yeh function HTML template ko browser me render karega
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    # Website ko local server par run karne ke liye
    app.run(debug=True, port=5000)