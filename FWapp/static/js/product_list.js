(() => {
  const modal = document.getElementById("productQuickViewModal");
  if (!modal) return;

  const imgEl = document.getElementById("pqvImage");
  const titleEl = document.getElementById("pqvTitle");
  const categoryEl = document.getElementById("pqvCategory");
  const skuEl = document.getElementById("pqvSku");
  const priceEl = document.getElementById("pqvPrice");
  const comparePriceEl = document.getElementById("pqvComparePrice");
  const discountEl = document.getElementById("pqvDiscount");
  const shortDescEl = document.getElementById("pqvShortDesc");
  const descEl = document.getElementById("pqvDesc");
  const stockEl = document.getElementById("pqvStock");

  function openModal() {
    modal.classList.add("is-open");
    modal.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
  }

  function closeModal() {
    modal.classList.remove("is-open");
    modal.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
  }

  async function loadProduct(url) {
    // Basic loading state
    titleEl.textContent = "Loading...";
    categoryEl.textContent = "";
    skuEl.textContent = "";
    priceEl.textContent = "";
    comparePriceEl.textContent = "";
    discountEl.textContent = "";
    shortDescEl.textContent = "";
    descEl.textContent = "";
    stockEl.textContent = "";
    imgEl.removeAttribute("src");
    imgEl.setAttribute("alt", "");

    const res = await fetch(url, { headers: { "Accept": "application/json" } });
    if (!res.ok) throw new Error("Failed to load product details");
    const data = await res.json();

    titleEl.textContent = data.name || "";
    categoryEl.textContent = data.category ? `Category: ${data.category}` : "";
    skuEl.textContent = data.sku ? `SKU: ${data.sku}` : "";

    const price = data.price ? `₹${data.price}` : "";
    priceEl.textContent = price;

    if (data.compare_price) {
      comparePriceEl.textContent = `₹${data.compare_price}`;
      comparePriceEl.style.display = "inline";
    } else {
      comparePriceEl.textContent = "";
      comparePriceEl.style.display = "none";
    }

    if (data.discount_percentage && data.discount_percentage > 0) {
      discountEl.textContent = `${data.discount_percentage}% OFF`;
      discountEl.style.display = "inline";
    } else {
      discountEl.textContent = "";
      discountEl.style.display = "none";
    }

    shortDescEl.textContent = data.short_description || "";
    descEl.textContent = data.description || "";

    const stockText =
      data.is_in_stock
        ? `In stock (${data.stock_quantity ?? 0} available)`
        : "Out of stock";
    stockEl.textContent = stockText;

    if (data.image) {
      imgEl.src = data.image;
      imgEl.alt = data.name || "Product image";
    }
  }

  // Click handler for product cards
  document.addEventListener("click", async (e) => {
    const trigger = e.target.closest(".product-quickview-trigger");
    if (!trigger) return;

    // Only open modal when clicking the image area (or the image itself)
    const clickedInsideImage = e.target.closest(".product-image");
    if (!clickedInsideImage) return;

    e.preventDefault();
    const url = trigger.getAttribute("data-detail-url");
    if (!url) return;

    openModal();
    try {
      await loadProduct(url);
    } catch (err) {
      titleEl.textContent = "Could not load product";
      descEl.textContent = "Please try again.";
      // keep modal open so user sees the error
      // eslint-disable-next-line no-console
      console.error(err);
    }
  });

  // Close handlers
  modal.addEventListener("click", (e) => {
    const shouldClose = e.target.closest("[data-close='true']");
    if (shouldClose) closeModal();
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && modal.classList.contains("is-open")) closeModal();
  });
})();


