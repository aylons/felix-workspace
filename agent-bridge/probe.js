JSON.stringify({title: document.title, url: location.href, htmlLen: document.documentElement.outerHTML.length, text: (document.body ? document.body.innerText.slice(0,2500) : '')})
