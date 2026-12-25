document.addEventListener("DOMContentLoaded", () => {
    const contentList = document.getElementById("icerik-listesi");
    if (contentList) {
        loadContents(contentList);

        const searchInput = document.getElementById("icerik-arama");
        const clearButton = document.getElementById("arama-temizle");
        if (searchInput) {
            searchInput.addEventListener("input", () => filterContents(contentList));
        }
        if (clearButton && searchInput) {
            clearButton.addEventListener("click", () => {
                searchInput.value = "";
                filterContents(contentList);
                searchInput.focus();
            });
        }
    }

    const contentForm = document.getElementById("icerik-formu");
    if (contentForm) {
        contentForm.addEventListener("submit", submitContent);
    }
});

async function loadContents(container) {
    const status = document.getElementById("icerik-durumu");

    try {
        const response = await fetch("/api/icerikler");
        if (!response.ok) {
            throw new Error("İçerikler alınamadı. Lütfen daha sonra tekrar deneyin.");
        }

        const contents = await response.json();
        if (!Array.isArray(contents)) {
            throw new Error("Sunucudan beklenmeyen bir yanıt alındı.");
        }

        for (const content of contents) {
            const card = document.createElement("article");
            card.className = "content-card";

            const title = document.createElement("h2");
            title.textContent = content.baslik ?? "Başlıksız içerik";

            const description = document.createElement("p");
            description.textContent = content.aciklama ?? "";

            const category = document.createElement("p");
            category.className = "category";
            category.textContent = `Kategori: ${content.bilgi ?? "Fotoğrafçılık"}`;

            card.append(title, description, category);
            container.append(card);
        }

        container.dataset.loaded = "true";
        status.textContent = contents.length === 0
            ? "Henüz içerik eklenmemiş. İlk notu sen ekleyebilirsin."
            : "";
        document.getElementById("icerik-arama").disabled = false;
        document.getElementById("arama-temizle").disabled = false;
        filterContents(container);
    } catch (error) {
        status.textContent = error.message || "İçerikler yüklenirken bir hata oluştu.";
    }
}

function filterContents(container) {
    if (container.dataset.loaded !== "true") {
        return;
    }

    const searchInput = document.getElementById("icerik-arama");
    const resultCount = document.getElementById("sonuc-sayaci");
    const noMatches = document.getElementById("eslesme-yok");
    const query = searchInput.value.trim().toLocaleLowerCase("tr-TR");
    const cards = container.querySelectorAll(".content-card");
    let matchCount = 0;

    for (const card of cards) {
        const title = card.querySelector("h2").textContent.trim().toLocaleLowerCase("tr-TR");
        const matches = title.includes(query);
        card.hidden = !matches;
        if (matches) {
            matchCount += 1;
        }
    }

    resultCount.textContent = `${matchCount} sonuç`;
    resultCount.hidden = false;
    noMatches.hidden = query.length === 0 || cards.length === 0 || matchCount > 0;
}

async function submitContent(event) {
    event.preventDefault();

    const form = event.currentTarget;
    const status = document.getElementById("form-durumu");
    const submitButton = form.querySelector('button[type="submit"]');
    const formData = new FormData(form);

    status.textContent = "İçerik kaydediliyor…";
    submitButton.disabled = true;

    try {
        const response = await fetch("/api/icerikler", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                baslik: formData.get("baslik"),
                aciklama: formData.get("aciklama"),
                bilgi: formData.get("bilgi"),
            }),
        });
        const result = await response.json();

        if (!response.ok) {
            status.textContent = result.hata || "İçerik kaydedilemedi.";
            return;
        }

        form.reset();
        status.textContent = "İçeriğin kaydedildi. İçerikler sayfasında görüntüleyebilirsin.";
    } catch (_error) {
        status.textContent = "Sunucuya ulaşılamadı. Lütfen bağlantını kontrol edip tekrar dene.";
    } finally {
        submitButton.disabled = false;
    }
}
