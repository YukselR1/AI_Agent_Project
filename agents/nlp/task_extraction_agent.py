import json

from agents.base_agent import BaseAgent
from langchain_ollama import ChatOllama


class TaskExtractionAgent(BaseAgent):

    def __init__(self):

        self.llm = ChatOllama(
            model="gemma3:4b",
            temperature=0.1
        )

    def run(self, state):

        context_chunks = state.get(
            "context_chunks",
            []
        )

        extracted_tasks = []

        for chunk in context_chunks:

            prompt = f"""
Aşağıdaki toplantı konuşmasını analiz et.

SADECE:
- gerçek görevleri
- gerçek riskleri
- gerçek organizasyonel kararları
çıkar.

-----------------------------------
KATI FİLTRELEME KURALLARI
-----------------------------------

1. Şunları KESİNLİKLE görev olarak çıkarma:
- genel sohbet
- dolgu konuşmalar
- bağlamsız kısa ifadeler
- anlamsız parçalar

ÖRNEK RED:
- "Bu durumu çöz"
- "Hallet"
- "Testlere yetiş"
- "Aradan çıkması lazım"
- "Sistem notlarını ekleyelim"
- "Taskları vireye giriyorum"

2. SADECE teknik veya operasyonel olarak somut işleri çıkar.

ÖRNEK KABUL:
- Redis Pub/Sub refaktörü
- EC2 otomatik kapatma scripti
- React render optimizasyonu
- Penetration testing
- KVKK anonimleştirmesi

3. Eğer personel ismi geçiyorsa:
assignee alanına yaz.

4. TASK alanında SADECE görevin kendisini yaz.
İsimleri task içine gömme.

5. Eğer görev yoksa boş liste [] döndür.

6. Uydurma görev üretme.

7. Açıklama yapma.

8. Markdown kullanma.

-----------------------------------
INTENT KURALLARI
-----------------------------------

TASK:
Somut teknik veya operasyonel iş.

RISK:
Sorun, gecikme, performans problemi,
tehlike veya kritik durum.

DECISION:
Organizasyonel politika,
zorunlu kural,
mimari karar,
süreç değişikliği.

ÖRNEK DECISION:
- GPU sunucuları manuel onay olmadan açık bırakılmayacak
- Tüm ajanlar loglarını Elasticsearch'e gönderecek
- Bundan sonra Redis mimarisi kullanılacak

Bunları TASK değil DECISION olarak çıkar.

-----------------------------------
JSON FORMAT
-----------------------------------

[
  {{
    "assignee": "...",
    "task": "...",
    "deadline": "...",
    "intent": "TASK | RISK | DECISION"
  }}
]

-----------------------------------
TOPLANTI METNİ
-----------------------------------

{chunk}
"""

            try:

                response = (
                    self.llm.invoke(prompt)
                    .content
                    .strip()
                )

                response = response.replace(
                    "```json",
                    ""
                )

                response = response.replace(
                    "```",
                    ""
                ).strip()

                parsed_tasks = json.loads(
                    response
                )

                if isinstance(
                    parsed_tasks,
                    dict
                ):

                    parsed_tasks = [
                        parsed_tasks
                    ]

                for task in parsed_tasks:

                    if not isinstance(
                        task,
                        dict
                    ):

                        continue

                    extracted_tasks.append({

                        "assignee":
                        task.get(
                            "assignee",
                            "UNASSIGNED"
                        ),

                        "task":
                        task.get(
                            "task",
                            ""
                        ),

                        "deadline":
                        task.get(
                            "deadline",
                            "Belirtilmemiş"
                        ),

                        "intent":
                        task.get(
                            "intent",
                            "TASK"
                        )
                    })

            except Exception as e:

                print(
                    "\nTASK EXTRACTION PARSE ERROR:"
                )

                print(e)

                print(
                    "\nFAILED CHUNK:"
                )

                print(chunk)

                continue

        state["tasks"] = extracted_tasks

        print(
            "\nTASK EXTRACTION SUCCESS"
        )

        return state