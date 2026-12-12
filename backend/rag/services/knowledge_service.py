from backend.rag.ingestion.indexer import indexer


class KnowledgeService:
    def add_profile(self, business_id: str, profile: dict) -> dict:
        sections = [
            ("identity", f"نام: {profile.get('name', '')}. نوع: {profile.get('trade', '')}. لحن: {profile.get('tone', '')}."),
            ("location", f"محدوده: {profile.get('city', '')}."),
            ("hours", f"ساعت کاری: {profile.get('hours', '')}."),
            ("offerings", f"خدمات: {profile.get('offerings', '')}."),
        ]
        if profile.get("notes"):
            sections.append(("notes", profile["notes"]))
        count = indexer.index_texts(business_id, sections)
        return {"success": True, "chunks_count": count}

    def add_file(self, file_path: str, business_id: str) -> dict:
        count = indexer.process_file(file_path, business_id)
        return {"success": True, "chunks_count": count}
