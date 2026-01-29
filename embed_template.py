# Auto-generated from templates/index.html - run: python build_embed.py

def get_index_html():
    return '''<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>뉴스 검색 챗봇</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --apple-bg: #f5f5f7;
            --apple-bg-card: #ffffff;
            --apple-text: #1d1d1f;
            --apple-text-secondary: #86868b;
            --apple-text-tertiary: #6e6e73;
            --apple-blue: #0071e3;
            --apple-blue-hover: #0077ed;
            --apple-border: #d2d2d7;
            --apple-border-light: #e8e8ed;
            --apple-radius: 12px;
            --apple-radius-lg: 18px;
            --apple-shadow: 0 2px 12px rgba(0, 0, 0, 0.04);
            --apple-shadow-hover: 0 4px 20px rgba(0, 0, 0, 0.06);
            --success: #34c759;
            --error: #ff3b30;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Noto Sans KR', 'Segoe UI', sans-serif;
            background: var(--apple-bg);
            min-height: 100vh;
            color: var(--apple-text);
            -webkit-font-smoothing: antialiased;
        }

        .page {
            max-width: 680px;
            margin: 0 auto;
            padding: 48px 24px 64px;
        }

        .header {
            text-align: center;
            margin-bottom: 40px;
        }

        .header h1 {
            font-size: 2rem;
            font-weight: 700;
            letter-spacing: -0.03em;
            color: var(--apple-text);
            margin-bottom: 8px;
        }

        .header .subtitle {
            font-size: 1.0625rem;
            color: var(--apple-text-secondary);
            font-weight: 400;
            line-height: 1.4;
        }

        .search-box {
            display: flex;
            gap: 12px;
            margin-bottom: 24px;
        }

        #keyword {
            flex: 1;
            padding: 16px 20px;
            border: 1px solid var(--apple-border);
            border-radius: var(--apple-radius);
            font-size: 1rem;
            font-family: inherit;
            background: var(--apple-bg-card);
            color: var(--apple-text);
            transition: border-color 0.2s, box-shadow 0.2s;
        }

        #keyword::placeholder {
            color: var(--apple-text-secondary);
        }

        #keyword:focus {
            outline: none;
            border-color: var(--apple-blue);
            box-shadow: 0 0 0 3px rgba(0, 113, 227, 0.12);
        }

        #searchBtn {
            padding: 16px 28px;
            background: var(--apple-blue);
            color: #fff;
            border: none;
            border-radius: var(--apple-radius);
            font-size: 1rem;
            font-weight: 600;
            font-family: inherit;
            cursor: pointer;
            transition: background 0.2s, transform 0.15s;
        }

        #searchBtn:hover {
            background: var(--apple-blue-hover);
            transform: scale(1.02);
        }

        #searchBtn:active {
            transform: scale(0.98);
        }

        #searchBtn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
            transform: none;
        }

        .loading {
            text-align: center;
            padding: 32px;
            color: var(--apple-text-secondary);
            font-size: 0.9375rem;
            display: none;
            border-radius: var(--apple-radius);
            background: var(--apple-bg-card);
            margin-bottom: 24px;
            box-shadow: var(--apple-shadow);
        }

        .spinner {
            border: 2px solid var(--apple-border-light);
            border-top-color: var(--apple-blue);
            border-radius: 50%;
            width: 28px;
            height: 28px;
            animation: spin 0.7s linear infinite;
            margin: 0 auto 14px;
        }

        @keyframes spin {
            to { transform: rotate(360deg); }
        }

        .error {
            background: #fff5f5;
            color: var(--error);
            padding: 14px 20px;
            border-radius: var(--apple-radius);
            margin-bottom: 24px;
            display: none;
            font-size: 0.9375rem;
            border: 1px solid #ffd2d2;
        }

        /* 요약 영역 - Apple 카드 */
        .summary-card {
            background: var(--apple-bg-card);
            padding: 24px 28px;
            border-radius: var(--apple-radius-lg);
            margin-bottom: 32px;
            box-shadow: var(--apple-shadow);
        }

        .summary-card .label {
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: var(--apple-text-secondary);
            margin-bottom: 10px;
        }

        .summary-card .body {
            font-size: 0.9375rem;
            line-height: 1.7;
            color: var(--apple-text);
            white-space: pre-wrap;
        }

        /* 뉴스 섹션 헤더 */
        .results-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 10px;
            margin-bottom: 16px;
        }

        .results-title {
            font-size: 1.25rem;
            font-weight: 600;
            letter-spacing: -0.02em;
            color: var(--apple-text);
        }

        .results-meta {
            font-size: 0.875rem;
            color: var(--apple-text-secondary);
        }

        .results-meta .count {
            font-weight: 600;
            color: var(--apple-blue);
        }

        /* 뉴스 리스트 - 10개 깔끔 카드 */
        .news-list {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .news-item {
            background: var(--apple-bg-card);
            border-radius: var(--apple-radius);
            padding: 20px 24px;
            box-shadow: var(--apple-shadow);
            transition: box-shadow 0.2s, transform 0.15s;
            border: 1px solid transparent;
        }

        .news-item:hover {
            box-shadow: var(--apple-shadow-hover);
        }

        .news-item-header {
            display: flex;
            align-items: flex-start;
            gap: 14px;
            margin-bottom: 10px;
        }

        .news-num {
            flex-shrink: 0;
            width: 28px;
            height: 28px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: var(--apple-bg);
            color: var(--apple-text-secondary);
            font-size: 0.8125rem;
            font-weight: 600;
            border-radius: 8px;
        }

        .news-title {
            flex: 1;
            font-size: 1rem;
            font-weight: 600;
            line-height: 1.4;
            color: var(--apple-text);
        }

        .news-title a {
            color: var(--apple-text);
            text-decoration: none;
            transition: color 0.2s;
        }

        .news-title a:hover {
            color: var(--apple-blue);
        }

        .news-snippet {
            font-size: 0.875rem;
            color: var(--apple-text-secondary);
            line-height: 1.5;
            margin-bottom: 12px;
            padding-left: 42px;
        }

        .news-content {
            font-size: 0.8125rem;
            color: var(--apple-text-tertiary);
            line-height: 1.6;
            padding: 14px 18px;
            background: var(--apple-bg);
            border-radius: 10px;
            margin-bottom: 12px;
            max-height: 160px;
            overflow-y: auto;
            padding-left: 42px;
        }

        .news-content::-webkit-scrollbar {
            width: 5px;
        }
        .news-content::-webkit-scrollbar-thumb {
            background: var(--apple-border);
            border-radius: 5px;
        }

        .news-link-wrap {
            padding-left: 42px;
        }

        .news-link {
            font-size: 0.875rem;
            font-weight: 500;
            color: var(--apple-blue);
            text-decoration: none;
            transition: color 0.2s;
        }

        .news-link:hover {
            color: var(--apple-blue-hover);
            text-decoration: underline;
        }

        /* 채팅 패널 */
        .chat-panel {
            margin-top: 40px;
            padding-top: 32px;
            border-top: 1px solid var(--apple-border-light);
        }

        .chat-title {
            font-size: 1.25rem;
            font-weight: 600;
            letter-spacing: -0.02em;
            color: var(--apple-text);
            margin-bottom: 6px;
        }

        .chat-title span {
            display: block;
            font-size: 0.875rem;
            color: var(--apple-text-secondary);
            font-weight: 400;
            margin-top: 4px;
        }

        .chat-box {
            display: flex;
            gap: 12px;
            margin: 20px 0 16px;
        }

        #chatInput {
            flex: 1;
            min-height: 48px;
            max-height: 120px;
            padding: 14px 18px;
            border-radius: var(--apple-radius);
            border: 1px solid var(--apple-border);
            font-size: 0.9375rem;
            font-family: inherit;
            line-height: 1.5;
            resize: vertical;
            background: var(--apple-bg-card);
            color: var(--apple-text);
            transition: border-color 0.2s, box-shadow 0.2s;
        }

        #chatInput:focus {
            outline: none;
            border-color: var(--apple-blue);
            box-shadow: 0 0 0 3px rgba(0, 113, 227, 0.12);
        }

        #chatInput::placeholder {
            color: var(--apple-text-secondary);
        }

        #chatBtn {
            padding: 14px 24px;
            border-radius: var(--apple-radius);
            border: none;
            background: var(--apple-blue);
            color: #fff;
            font-size: 0.9375rem;
            font-weight: 600;
            font-family: inherit;
            cursor: pointer;
            white-space: nowrap;
            transition: background 0.2s, transform 0.15s;
        }

        #chatBtn:hover {
            background: var(--apple-blue-hover);
            transform: scale(1.02);
        }

        #chatBtn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
            transform: none;
        }

        .chat-messages {
            max-height: 320px;
            overflow-y: auto;
            padding-right: 4px;
        }

        .chat-messages::-webkit-scrollbar {
            width: 5px;
        }
        .chat-messages::-webkit-scrollbar-thumb {
            background: var(--apple-border);
            border-radius: 5px;
        }

        .chat-message {
            margin-bottom: 14px;
        }

        .chat-message.user .bubble {
            margin-left: auto;
            margin-right: 0;
            max-width: 88%;
            background: var(--apple-blue);
            color: #fff;
        }

        .chat-message.bot .bubble {
            margin-right: auto;
            margin-left: 0;
            max-width: 88%;
            background: var(--apple-bg-card);
            color: var(--apple-text);
            border: 1px solid var(--apple-border-light);
            box-shadow: var(--apple-shadow);
        }

        .bubble {
            padding: 14px 18px;
            border-radius: 18px;
            font-size: 0.9375rem;
            line-height: 1.55;
            white-space: pre-wrap;
        }

        .bubble-label {
            font-size: 0.6875rem;
            font-weight: 600;
            margin-bottom: 6px;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        .chat-message.user .bubble-label {
            color: rgba(255, 255, 255, 0.85);
        }

        .chat-message.bot .bubble-label {
            color: var(--apple-text-secondary);
        }
    </style>
</head>
<body>
    <div class="page">
        <header class="header">
            <h1>뉴스 검색 챗봇</h1>
            <p class="subtitle">키워드를 입력하면 관련 뉴스 10건을 모아 요약하고, 궁금한 점을 물어볼 수 있어요.</p>
        </header>

        <div class="search-box">
            <input type="text" id="keyword" placeholder="검색할 키워드" autofocus>
            <button id="searchBtn" onclick="searchNews()">검색</button>
        </div>

        <div class="loading" id="loading">
            <div class="spinner"></div>
            뉴스를 검색하고 요약하는 중...
        </div>

        <div class="error" id="error"></div>

        <div id="results"></div>

        <div class="chat-panel" id="chatPanel" style="display: none;">
            <div class="chat-title">
                뉴스와 대화하기
                <span>불러온 뉴스 내용을 바탕으로 궁금한 점을 물어보세요. (Gemini 2.5 Flash)</span>
            </div>
            <div class="chat-box">
                <textarea id="chatInput" placeholder="예) 핵심만 요약해줘 / 왜 이런 일이 있었어?"></textarea>
                <button id="chatBtn" onclick="askNewsChat()">질문</button>
            </div>
            <div class="chat-messages" id="chatMessages"></div>
        </div>
    </div>

    <script>
        const keywordInput = document.getElementById('keyword');
        const searchBtn = document.getElementById('searchBtn');
        const loading = document.getElementById('loading');
        const error = document.getElementById('error');
        const results = document.getElementById('results');
        const chatPanel = document.getElementById('chatPanel');
        const chatInput = document.getElementById('chatInput');
        const chatBtn = document.getElementById('chatBtn');
        const chatMessages = document.getElementById('chatMessages');

        keywordInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') searchNews();
        });

        if (chatInput) {
            chatInput.addEventListener('keydown', (e) => {
                if (e.ctrlKey && e.key === 'Enter') askNewsChat();
            });
        }

        async function searchNews() {
            const keyword = keywordInput.value.trim();
            if (!keyword) {
                showError('키워드를 입력해주세요.');
                return;
            }

            error.style.display = 'none';
            results.innerHTML = '';
            if (chatMessages) chatMessages.innerHTML = '';
            if (chatPanel) chatPanel.style.display = 'none';
            loading.style.display = 'block';
            searchBtn.disabled = true;

            try {
                const response = await fetch('/search', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ keyword })
                });
                const data = await response.json();

                if (!response.ok) {
                    throw new Error(data.error || '검색 중 오류가 발생했습니다.');
                }
                displayResults(data);
            } catch (err) {
                showError(err.message);
            } finally {
                loading.style.display = 'none';
                searchBtn.disabled = false;
            }
        }

        function displayResults(data) {
            let html = '';

            if (data.summary) {
                html += `
                    <div class="summary-card">
                        <div class="label">요약</div>
                        <div class="body">${escapeHtml(data.summary)}</div>
                    </div>
                `;
            }

            html += `
                <div class="results-header">
                    <h2 class="results-title">뉴스</h2>
                    <div class="results-meta">
                        <span class="count">${data.count || 0}건</span> · ${escapeHtml(data.keyword || '')}
                    </div>
                </div>
            `;

            if (data.news && data.news.length > 0) {
                html += '<div class="news-list">';
                data.news.forEach((item, index) => {
                    const num = index + 1;
                    html += `
                        <article class="news-item">
                            <div class="news-item-header">
                                <span class="news-num">${num}</span>
                                <div class="news-title">
                                    <a href="${escapeHtml(item.link)}" target="_blank" rel="noopener">${escapeHtml(item.title)}</a>
                                </div>
                            </div>
                            ${item.snippet ? `<div class="news-snippet">${escapeHtml(item.snippet)}</div>` : ''}
                            ${item.content ? `<div class="news-content">${escapeHtml(item.content)}</div>` : ''}
                            <div class="news-link-wrap">
                                <a href="${escapeHtml(item.link)}" target="_blank" rel="noopener" class="news-link">원문 보기</a>
                            </div>
                        </article>
                    `;
                });
                html += '</div>';
            }

            results.innerHTML = html;

            if (data.news && data.news.length > 0 && chatPanel) {
                chatPanel.style.display = 'block';
            }
        }

        async function askNewsChat() {
            const question = (chatInput?.value || '').trim();
            if (!question) {
                showError('뉴스에 대해 물어볼 내용을 입력해주세요.');
                return;
            }
            error.style.display = 'none';
            addChatMessage('user', question);
            chatInput.value = '';

            try {
                chatBtn.disabled = true;
                chatBtn.textContent = '생각 중...';

                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ question })
                });
                const data = await response.json();

                if (!response.ok) {
                    throw new Error(data.error || '대화 중 오류가 발생했습니다.');
                }
                addChatMessage('bot', data.answer || '답변을 가져오지 못했습니다.');
            } catch (err) {
                showError(err.message);
            } finally {
                chatBtn.disabled = false;
                chatBtn.textContent = '질문';
            }
        }

        function addChatMessage(role, text) {
            if (!chatMessages) return;
            const wrapper = document.createElement('div');
            wrapper.className = `chat-message ${role}`;
            const bubble = document.createElement('div');
            bubble.className = 'bubble';
            const label = document.createElement('div');
            label.className = 'bubble-label';
            label.textContent = role === 'user' ? '나' : '봇';
            const body = document.createElement('div');
            body.textContent = text;
            bubble.appendChild(label);
            bubble.appendChild(body);
            wrapper.appendChild(bubble);
            chatMessages.appendChild(wrapper);
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }

        function showError(message) {
            error.textContent = message;
            error.style.display = 'block';
        }

        function escapeHtml(text) {
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }
    </script>
</body>
</html>
'''
