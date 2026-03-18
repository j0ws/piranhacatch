# 🧬 Bioo: O SaaS de Intermediação Fluida para Autônomos

> **A sua presença digital completa (Página Pública + Gestão Privada) em 60 segundos, sem custo inicial.**

## 💡 A Proposta de Valor: Instâncias "Double-Faced"

O Bioo redefine como microempreendedores (Psicólogos, Nutricionistas, Tatuadores, etc.) operam na era digital. Ao invés de contratar um criador de sites de um lado e um sistema de gestão de outro, oferecemos uma **Instância de Duas Faces (Double-Faced Instance)**:

*   🌐 **A Face Pública (Vitrine):** Uma Landing Page ultrarrápida (estilo Carrd), focada em conversão, onde seus clientes conhecem seu trabalho e agendam horários.
*   🔒 **A Face Privada (Dashboard):** Um painel de controle minimalista para gerenciar clientes, finanças, agendamentos e automações.

Tudo isso com uma interface "Camaleão" que se adapta magicamente ao seu nicho profissional através de metadados.

---

## 🏗️ Arquitetura Técnica (Stack 2026)

Construído para escalar sem atritos e operar com custo marginal quase zero no início:

*   **Backend:** Python 3.12+ (FastAPI) 🚀 + Supabase (PostgreSQL 16+ com forte uso de `JSONB`).
*   **Frontend:** Next.js 15+ (App Router) ⚛️ + Tailwind CSS + Shadcn/UI para componentes acessíveis e elegantes.
*   **Infraestrutura:** Vercel (Edge Functions) + Cloudflare Workers ☁️, garantindo um "Zero Cost Scaling" até que a tração justifique os custos.

---

## ✨ Principais Funcionalidades

*   ⚡ **Onboarding de 60 Segundos:** Digite seu nome, profissão e pronto. A interface Camaleão monta sua página pública e dashboard customizados instantaneamente.
*   📅 **Agendamento via Link Mágico:** Sem senhas para os clientes. Eles clicam, escolhem o horário e confirmam via Magic Link.
*   🤖 **Automação de Push (WhatsApp/E-mail):** Lembretes de consulta, cobranças e mensagens de follow-up disparadas automaticamente por eventos no banco de dados.

---

## 🐈‍⬛ O "Pulo do Gato" Técnico: Multitenancy Enxuto

Como mantemos a operação tão flexível e barata? O segredo está no uso inteligente de **`tenant_id` e `JSONB`** no PostgreSQL (Supabase).

Em vez de criar tabelas complexas para cada profissão (ex: `prontuario_psicologia`, `ficha_tatuagem`), usamos uma estrutura enxuta de *Row-Level Security* baseada no `tenant_id`. 

As especificidades de cada profissão (campos customizados, preferências de UI, metadados) são armazenadas em colunas `JSONB`. Isso permite que a mesma base de código e estrutura de banco de dados sirva a um Psicólogo e a um Tatuador, enquanto a interface do Next.js consome o JSON para "camuflar" a aplicação, adaptando vocabulário e módulos visíveis em tempo real.

---

## 🥊 Tabela Comparativa: Tradicional vs. OmniInstância

| Funcionalidade / Abordagem | 🦖 Softwares Tradicionais | 🧬 Bioo (OmniInstância) |
| :--- | :--- | :--- |
| **Setup Inicial** | Dias ou semanas (implantação) | ⚡ 60 Segundos |
| **Arquitetura** | Monolitos ou Microserviços caros | ☁️ Serverless / Edge (Custo Zero Inicial) |
| **Custo Base** | Mensalidade fixa alta | 💸 Freemium / Pay-as-you-grow real |
| **Experiência do Cliente** | Logins complexos, múltiplos apps | 🪄 Agendamento fluido via Magic Link |
| **Customização** | Rígida ou requer desenvolvedor | 🦎 Interface Camaleão via Metadados JSONB |
| **Ferramentas** | Fragmentadas (Site + ERP separados) | 🎭 Double-Faced (Pública + Privada integradas) |

---

## 🚀 Guia de Instalação Rápida (Local)

Pronto para contribuir ou rodar sua própria instância de desenvolvimento? Siga os passos:

### Pré-requisitos
*   Node.js 20+ & pnpm
*   Python 3.12+ & Poetry
*   CLI do Supabase

### 1. Clonando o repositório
```bash
git clone https://github.com/sua-org/bioo.git
cd bioo
```

### 2. Setup do Backend (FastAPI + Supabase)
```bash
cd apps/backend
poetry install
supabase start # Inicia o banco de dados e os serviços locais do Supabase
cp .env.example .env # Configure as chaves locais do Supabase
poetry run uvicorn app.main:app --reload
```

### 3. Setup do Frontend (Next.js)
```bash
cd ../../apps/frontend
pnpm install
cp .env.example .env.local # Aponte para a API local e Supabase
pnpm run dev
```
> Acesse `http://localhost:3000` para a aplicação e `http://localhost:8000/docs` para o Swagger da API.

---

## 🗺️ Roadmap de Evolução

*   ✅ **Fase 1: MVP Psicologia (Q3 2026)**
    *   Foco exclusivo em terapeutas.
    *   Agendamento, prontuários simplificados via JSONB e landing page minimalista.
*   🚧 **Fase 2: Expansão de Módulos Verticais (Q1 2027)**
    *   Abertura para Nutricionistas e Tatuadores.
    *   Motor de adaptação de metadados ("Camaleão") aprimorado.
    *   Automações de WhatsApp nativas.
*   🔮 **Fase 3: IA de Atendimento Autônomo (Q3 2027)**
    *   Integração de LLMs para triagem inicial de clientes.
    *   Assistente virtual no dashboard para insights financeiros e preditivos ("Você tem buracos na agenda de sexta-feira, deseja criar uma promoção?").

---
*Construído com suor, código e café por builders focados no futuro do trabalho independente.* 🚀

