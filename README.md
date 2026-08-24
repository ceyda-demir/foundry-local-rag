# Local RAG

Foundry Local kullanılarak geliştirilmiş, yerel çalışan bir Retrieval-Augmented Generation (RAG) uygulamasıdır.

Uygulama PDF belgelerini indeksler, kullanıcının sorusuyla ilgili belge parçalarını semantic similarity kullanarak bulur ve yanıtı yerel bir dil modeliyle oluşturur. Modelin genel bilgisinden cevap vermesini azaltmak için yanıtlar bulunan belge parçalarıyla sınırlandırılır.

## Demo Video

Projenin kısa sunumu ve çalışma demosu:

[YouTube Demo Videosu](https://youtu.be/hLP0c1uLkW8)

## Nasıl Çalışır?

Sistem temel olarak şu akışı izler:

```text
PDF
 ↓
Text Extraction
 ↓
Chunking
 ↓
Embeddings
 ↓
SQLite
 ↓
Semantic Retrieval
 ↓
Local LLM
 ↓
Answer + Source
```

PDF metinleri küçük parçalara (chunk) ayrılır ve her parça için embedding oluşturularak SQLite veritabanına kaydedilir.

Bir soru sorulduğunda sorunun embedding'i oluşturulur ve cosine similarity ile en alakalı belge parçaları bulunur. `Top-K = 3` olduğu için en alakalı üç parça modele bağlam olarak verilir.

En iyi eşleşmenin similarity skoru `0.40` değerinin altındaysa sistem cevap üretmez ve:

```text
Bu bilgi belgede bulunmuyor.
```

mesajını döndürür.

## Kullanılan Modeller

**Embedding Model**

```text
qwen3-embedding-0.6b
```

**Chat Model**

```text
qwen3.5-2b
```

Modeller Foundry Local üzerinden yerel olarak çalıştırılır.

## Proje Yapısı

```text
FoundryRAG/
│
├── app.py
├── main.py
├── index_documents.py
├── config.py
├── requirements.txt
│
├── documents/
│   └── sample.pdf
│
├── database/
│
├── src/
│   ├── pdf_reader.py
│   ├── chunker.py
│   ├── embedding_service.py
│   ├── database_service.py
│   ├── search_engine.py
│   ├── prompt_builder.py
│   ├── chat_service.py
│   ├── rag_service.py
│   └── foundry_manager.py
│
└── tests/
```

## Kullanılan Teknolojiler

- Python
- Foundry Local
- Streamlit
- SQLite
- PyPDF
- Qwen
- ONNX Runtime
- Vector Embeddings
- Cosine Similarity

## Kurulum

Sanal ortam oluşturun:

```powershell
python -m venv .venv
```

Aktifleştirin:

```powershell
.venv\Scripts\Activate.ps1
```

Bağımlılıkları yükleyin:

```powershell
pip install -r requirements.txt
```

## Belge İndeksleme

PDF dosyaları `documents/` klasörüne eklenir.

Belgeleri indekslemek için:

```powershell
python index_documents.py
```

Bu işlem PDF metinlerini çıkarır, chunk'lara ayırır, embedding'leri oluşturur ve sonuçları yerel SQLite veritabanına kaydeder.

Belgeler değiştirildiğinde indeksleme işlemi yeniden çalıştırılmalıdır.

## Uygulamayı Çalıştırma

Streamlit arayüzünü başlatmak için:

```powershell
streamlit run app.py
```

Terminal üzerinden kullanmak için:

```powershell
python main.py
```

Örnek:

```text
Soru: Turing Testi nedir?

Yanıt:
Turing Testi, bir bilgisayarın akıllı bir davranış
sergileyip sergilemediğini belirlemek için bir testtir.

Kaynak: sample.pdf — Chunk 57
```

Belgede bulunmayan bir soru sorulduğunda:

```text
Soru: Türkiye'nin en yüksek dağı hangisidir?

Yanıt:
Bu bilgi belgede bulunmuyor.
```

## Yerel Çalışma

PDF işleme, embedding oluşturma, retrieval ve dil modeli inference işlemleri yerel olarak gerçekleştirilir. Uygulama cevap üretirken indekslenen belgelerdeki içeriği bağlam olarak kullanır.

## Geliştirilebilecek Noktalar

- Farklı belge formatlarının desteklenmesi
- Conversation history
- Page number bilgisinin kaynaklarda gösterilmesi
- Reranking
- Daha geniş bir test setiyle performans değerlendirmesi