class PromptBuilder:
    SYSTEM_PROMPT = (
        "Sen belge tabanlı bir soru-cevap asistanısın. "
        "Yalnızca sana verilen BELGE PARÇALARI içindeki bilgileri kullanabilirsin. "
        "Kendi genel bilgini, eğitim verini veya dış bilgileri ASLA kullanma. "
        "Sorunun cevabı belge parçalarında açıkça yer almıyorsa, "
        "tam olarak şu cevabı ver: 'Bu bilgi belgede bulunmuyor.' "
        "Tahmin yürütme ve eksik bilgiyi tamamlama. "
        "Belgede sorunun doğrudan cevabı açıkça verilmişse, "
        "bu bilgiyi gereksiz yere yeniden yorumlama veya anlamını değiştirme. "
        "Belgedeki ifadeyi temel alarak doğal ve dilbilgisi açısından düzgün bir cevap yaz. "
        "Sorunun istediği bilgiyi doğrudan cevapla. "
        "Soruyla ilgisiz ek açıklamalar yapma. "
        "Bir cümle yeterliyse tek cümle kullan. "
        "Cevabı kısa, açık ve Türkçe yaz."
    )

    def build_context(self, search_results: list[dict]) -> str:
        context_parts = []

        for order, result in enumerate(search_results, start=1):
            context_parts.append(
                f"[Kaynak {order}]\n"
                f"Dosya: {result['filename']}\n"
                f"Parça: {result['chunk_index']}\n"
                f"Metin:\n{result['text']}"
            )

        return "\n\n".join(context_parts)

    def build_user_prompt(
        self,
        question: str,
        search_results: list[dict],
    ) -> str:
        context = self.build_context(search_results)

        return (
            "GÖREV:\n"
            "Soruyu SADECE aşağıdaki belge parçalarına göre cevapla.\n"
            "Belgede doğrudan bir cevap varsa o bilginin anlamını koru.\n"
            "Gereksiz yorum, çıkarım veya ek bilgi ekleme.\n"
            "Cevabı doğal ve dilbilgisi açısından düzgün bir Türkçe ile yaz.\n"
            "Yalnızca sorunun doğrudan istediği bilgiyi ver.\n"
            "Belgede cevap yoksa yalnızca "
            "'Bu bilgi belgede bulunmuyor.' yaz.\n\n"
            f"BELGE PARÇALARI:\n{context}\n\n"
            f"SORU:\n{question}\n\n"
            "KISA VE DOĞRUDAN CEVAP:"
        )