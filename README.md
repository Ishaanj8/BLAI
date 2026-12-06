# BHARAT LEGAL AI

An intelligent legal assistant for India built with React, TypeScript, and Tailwind CSS. AI chat and document summaries use a local Ollama service.

## Features

- **Document Analysis**: Upload and analyze legal documents (PDF, DOCX, TXT) with AI-powered risk assessment
- **Legal Chat Assistant**: Ask questions about Indian laws and get AI-powered responses
- **Multi-language Support**: English, Hindi, Telugu, Tamil, Kannada, and Bengali
- **Risk Detection**: Automatic identification of unfair clauses and legal risks
- **Legal References**: Comprehensive database of Indian legal acts and sections
- **Responsive Design**: Works on desktop, tablet, and mobile devices

## Setup Instructions

### Prerequisites

1. **Node.js**: Install Node.js (version 18 or higher)
   ```bash
   # Using Homebrew (macOS)
   brew install node

   # Or download from https://nodejs.org/
   ```

2. **Ollama (optional)**: Install [Ollama](https://ollama.com/) and download the configured model if you want to use AI chat and document summaries. The app itself can start without Ollama; those AI actions will show a connection message until the service is running.

### Installation

1. Clone or download the project
2. Install dependencies:
   ```bash
   npm install
   ```

2. Start the development server:
   ```bash
   npm run dev
   ```

3. Open the URL printed in the terminal (usually `http://localhost:5173`).

To enable AI features, start Ollama and make sure the model configured by `VITE_OLLAMA_MODEL` is installed. Defaults are `http://localhost:11434/api/chat` and `qwen2.5:7b`.

### Build for Production

```bash
npm run build
```

## API Integration

The app integrates with Ollama through the following functions:

### Document Analysis
- **Function**: `analyzeDocument(text, docType, language)`
- **Purpose**: Analyzes legal documents and identifies clauses, risks, and insights
- **Returns**: Structured analysis with risk scores, clause breakdowns, and recommendations

### Chat Responses
- **Function**: `sendChatMessage(messages, language, documentContext)`
- **Purpose**: Generates AI-powered responses to legal questions
- **Features**: Context-aware responses, legal references, multi-language support

### Legal Search
- **Function**: `searchLegalDatabase(query, language)`
- **Purpose**: Searches through Indian legal knowledge base
- **Returns**: Relevant legal information and act references

### Notice Reply Generation
- **Function**: `generateNoticeReply(noticeText, replyType, language)`
- **Purpose**: Generates appropriate responses to legal notices
- **Types**: Eviction, termination, complaint, response, and other notices

## Project Structure

```
src/
├── components/          # React components
│   ├── Chat/           # Chat interface
│   ├── Dashboard/      # Main dashboard
│   ├── Documents/      # Document management
│   ├── Layout/         # Header, sidebar, etc.
│   ├── Notices/        # Legal notices
│   └── Search/         # Legal search
├── data/               # Static data
│   ├── legalKnowledge.ts  # Indian legal acts
│   └── translations.ts    # Multi-language support
├── store/              # Zustand state management
│   └── appStore.ts     # Main application state
├── types/              # TypeScript type definitions
│   └── index.ts        # Core types
├── utils/              # Utility functions
│   ├── api.ts          # Gemini AI integration
│   └── cn.ts           # Class name utility
└── App.tsx             # Main application component
```

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `VITE_OLLAMA_API_URL` | Ollama chat API URL | No (defaults to `http://localhost:11434/api/chat`) |
| `VITE_OLLAMA_MODEL` | Ollama model name | No (defaults to `qwen2.5:7b`) |

## Supported Document Types

- Rental Agreements
- Employment Contracts
- FIR Copies
- Legal Notices
- Property Agreements
- Affidavits
- Court Orders
- Government Documents
- Other Documents

## Legal Disclaimer

**This application is for informational purposes only and does not constitute legal advice.** While BHARAT LEGAL AI uses advanced AI to analyze documents and answer questions, it should not be considered a substitute for professional legal counsel. Always consult with qualified legal professionals for your specific legal needs.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support or questions:
- Create an issue on GitHub
- Contact the development team
- Check the documentation

---

**Built with ❤️ for Indian citizens to make legal information more accessible.**
