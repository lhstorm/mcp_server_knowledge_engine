# Generic PDF MCP Server

A flexible Model Context Protocol (MCP) server that provides intelligent search and retrieval capabilities for any collection of PDF documents. This server converts PDFs to searchable markdown format and provides fast, context-aware search using TF-IDF scoring and proximity matching.

## 🚀 Features

- **📄 Universal PDF Processing**: Works with any PDF document collection
- **🔍 Intelligent Search**: TF-IDF scoring with proximity matching for relevant results
- **⚙️ Fully Configurable**: JSON-based configuration for complete customization
- **🎯 Domain-Specific**: Configure keywords for your specific domain
- **⚡ Fast Performance**: Cached processing and search indexing
- **🛠️ Easy Management**: Built-in tools for adding PDFs and generating configs
- **🔗 MCP Integration**: Ready-to-use with Claude Desktop

## 📋 Quick Start

### 1. Installation

```bash
# Clone or download the project
git clone <https://github.com/lhstorm/mcp_server_knowledge_engine.git>
cd generic-pdf-server

# Install dependencies
pip install -r requirements.txt
```

### 2. Create Your Server

```bash
# Interactive setup
python manage_server.py create-config

# This will ask you for:
# - Server name (e.g., 'legal-docs-server')
# - Display name (e.g., 'Legal Documents Server')
# - PDF folder location
# - Domain-specific keywords
```

### 3. Add PDF Documents

```bash
# Add individual PDFs
python manage_server.py add-pdf /path/to/document.pdf
python manage_server.py add-pdf /path/to/another-doc.pdf

# Or copy PDFs directly to your configured folder
```

### 4. Process Documents

```bash
# Convert PDFs to searchable format
python manage_server.py process-pdfs
```

### 5. Generate MCP Configuration

```bash
# Generate configuration for Claude Desktop
python generate_mcp_config.py --merge

# Or get the config to copy manually
python generate_mcp_config.py
```

### 6. Start Using with Claude

Restart Claude Desktop and start asking questions about your documents!

## 📁 Project Structure

```
generic-pdf-server/
├── server.py              # Main MCP server (generic)
├── config.py              # Configuration management
├── manage_server.py       # Server management utility
├── generate_mcp_config.py # MCP config generator
├── convert_pdfs.py        # PDF conversion utility
├── server_config.json     # Your server configuration
├── requirements.txt       # Python dependencies
└── docs/                  # Your PDF documents (configurable)
    ├── document1.pdf
    ├── document2.pdf
    └── markdown/          # Auto-generated markdown files
        ├── .pdf_cache.json
        ├── .search_index.pkl
        └── *.md files
```

## ⚙️ Configuration

The server is configured via `server_config.json`:

```json
{
  "server": {
    "name": "my-docs-server",
    "display_name": "My Documents Server", 
    "description": "Search through my PDF collection",
    "version": "1.0.0"
  },
  "storage": {
    "pdf_folder": "./docs",
    "markdown_folder": "./docs/markdown",
    "domain_keywords": ["keyword1", "keyword2", "domain-term"]
  },
  "tools": {
    "search": {
      "name": "search_docs",
      "description": "Search through PDF documentation"
    },
    "list": {
      "name": "list_docs", 
      "description": "List all available documents"
    },
    "content": {
      "name": "get_document_content",
      "description": "Get full content from documents"
    },
    "max_results_default": 5
  },
  "processing": {
    "cache_enabled": true,
    "parallel_processing": true,
    "max_file_size_mb": 50,
    "context_size": 500
  }
}
```

## 🛠️ Management Commands

### Server Management
```bash
# Create new configuration
python manage_server.py create-config

# Test configuration
python manage_server.py test

# Generate MCP config
python manage_server.py generate-mcp-config
```

### PDF Management
```bash
# List all PDFs
python manage_server.py list-pdfs

# Add PDF
python manage_server.py add-pdf document.pdf

# Remove PDF  
python manage_server.py remove-pdf document.pdf

# Process all PDFs
python manage_server.py process-pdfs
```

### MCP Configuration
```bash
# Print MCP config
python generate_mcp_config.py

# Automatically merge with Claude Desktop config
python generate_mcp_config.py --merge

# Save to file
python generate_mcp_config.py --output my_mcp_config.json
```

## 💡 Usage Examples

### Legal Documents Server
```json
{
  "server": {
    "name": "legal-docs-server",
    "display_name": "Legal Documents Server"
  },
  "storage": {
    "domain_keywords": ["contract", "liability", "jurisdiction", "plaintiff", "defendant"]
  }
}
```

### Technical Documentation Server
```json
{
  "server": {
    "name": "tech-docs-server", 
    "display_name": "Technical Documentation Server"
  },
  "storage": {
    "domain_keywords": ["API", "function", "class", "method", "parameter", "return"]
  }
}
```

### Research Papers Server
```json
{
  "server": {
    "name": "research-server",
    "display_name": "Research Papers Server"
  },
  "storage": {
    "domain_keywords": ["hypothesis", "methodology", "results", "conclusion", "analysis"]
  }
}
```

## 🔧 Available MCP Tools

Each server provides three configurable tools:

1. **Search Tool** (default: `search_docs`)
   - Intelligent search through all documents
   - TF-IDF scoring with proximity matching
   - Returns relevant excerpts with context

2. **List Tool** (default: `list_docs`)  
   - Lists all available documents
   - Shows document metadata and page counts

3. **Content Tool** (default: `get_document_content`)
   - Retrieves full document content
   - Can fetch specific pages
   - Includes complete markdown formatting

## 🎯 Domain Customization

The server adapts to your domain through:

- **Domain Keywords**: Configure terms important to your field
- **Tool Names**: Customize tool names (e.g., `search_legal_docs`)  
- **Descriptions**: Tailor descriptions for your use case
- **Context Size**: Adjust how much context to return in search results

## 🔍 Search Features

- **TF-IDF Scoring**: Ranks results by relevance
- **Proximity Matching**: Boosts results where query terms appear together  
- **Context Extraction**: Returns relevant snippets around matches
- **Multi-word Queries**: Handles complex search queries effectively
- **Domain Awareness**: Recognizes configured domain keywords

## 📊 Performance Features

- **Incremental Processing**: Only processes new/changed PDFs
- **Search Index Caching**: Fast startup after initial processing
- **Background Processing**: Server starts immediately while indexing continues
- **Memory Efficient**: Markdown conversion reduces memory usage

## 🐛 Troubleshooting

### Common Issues

**Server not connecting:**
- Check Python path in MCP configuration
- Verify `server.py` has execute permissions
- Ensure configuration file exists and is valid

**PDFs not processing:**
- Confirm PDF folder path exists
- Check file permissions
- Verify PDFs are not corrupted

**Search returns no results:**
- Wait for initial processing to complete
- Check if markdown files were created
- Try broader search terms

### Debug Mode
```bash
# Run server with debug output
export PDF_FOLDER="/path/to/pdfs"
python server.py 2>&1 | tee server.log
```

### Validation
```bash
# Test your configuration
python manage_server.py test

# Check configuration syntax
python -c "from config import load_config_from_env_or_file; print('Config OK')"
```

## 🚀 Advanced Usage

### Multiple Servers
You can run multiple specialized servers:

```bash
# Legal documents server
python manage_server.py --config legal_config.json create-config

# Technical docs server  
python manage_server.py --config tech_config.json create-config

# Research papers server
python manage_server.py --config research_config.json create-config
```

### Batch Processing
```bash
# Process multiple PDF folders
for folder in docs legal_docs tech_docs; do
    python convert_pdfs.py "$folder" "$folder/markdown"
done
```

### Custom Keywords
Configure domain-specific keywords for better search relevance:

```json
{
  "storage": {
    "domain_keywords": [
      "algorithm", "data structure", "complexity",
      "optimization", "performance", "scalability"
    ]
  }
}
```

## 🔄 Migration from QuantConnect Server

If you're migrating from the original QuantConnect server:

1. **Backup your data**:
   ```bash
   cp -r quantconnect-docs quantconnect-docs-backup
   ```

2. **Create new configuration**:
   ```bash
   python manage_server.py create-config
   # Use your existing folder paths when prompted
   ```

3. **Update your MCP config**:
   ```bash
   python generate_mcp_config.py --merge
   ```

4. **Test the migration**:
   ```bash
   python manage_server.py test
   ```

## 📝 Version History

- **v2.0.0**: Complete refactor to generic, configurable server
- **v1.0.0**: QuantConnect-specific implementation (legacy)

## 🤝 Contributing

To extend the server:

1. **Add new document formats**: Extend conversion in `server.py`
2. **Improve search**: Enhance the `SearchIndex` class  
3. **Add specialized tools**: Create domain-specific search functions
4. **Performance optimization**: Implement parallel processing or database storage

## 📄 License

This project is open source. See the license file for details.

---

**Ready to get started?** Run `python manage_server.py create-config` to create your first PDF server! 🎉