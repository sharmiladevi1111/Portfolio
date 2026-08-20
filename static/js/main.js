document.addEventListener('DOMContentLoaded', function () {
  /* Shrink navbar border on scroll */
  var nav = document.querySelector('.site-nav');
  if (nav) {
    window.addEventListener('scroll', function () {
      nav.style.borderBottomColor = window.scrollY > 20 ? 'rgba(232,163,61,0.25)' : 'transparent';
    });
  }

  /* Terminal hero typing animation */
  var el = document.getElementById('terminal-typed');
  if (el) {
    var script = JSON.parse(el.dataset.script || '[]');
    var lineIndex = 0, charIndex = 0;
    var speed = 22;

    function typeNext() {
      if (lineIndex >= script.length) return;
      var entry = script[lineIndex];
      var lineEl = document.createElement('div');
      lineEl.className = 'terminal-line';
      if (entry.type === 'comment') lineEl.classList.add('terminal-comment');
      el.appendChild(lineEl);

      var prefix = '';
      if (entry.type === 'cmd') {
        var promptSpan = document.createElement('span');
        promptSpan.className = 'prompt';
        promptSpan.textContent = '$ ';
        lineEl.appendChild(promptSpan);
      }

      var textNode = document.createTextNode('');
      lineEl.appendChild(textNode);
      var text = entry.text;

      function typeChar() {
        if (charIndex < text.length) {
          textNode.textContent += text.charAt(charIndex);
          charIndex++;
          setTimeout(typeChar, entry.type === 'comment' ? speed / 2 : speed);
        } else {
          charIndex = 0;
          lineIndex++;
          setTimeout(typeNext, entry.pause || 260);
        }
      }
      typeChar();
    }

    var cursor = document.createElement('span');
    cursor.className = 'terminal-cursor';
    setTimeout(function(){
      typeNext();
      setTimeout(function(){ el.appendChild(cursor); }, script.length * 400);
    }, 400);
  }

  /* Skill bar fill-in animation on scroll */
  var bars = document.querySelectorAll('.skill-bar-fill');
  if (bars.length && 'IntersectionObserver' in window) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          var bar = entry.target;
          bar.style.width = bar.dataset.width;
          observer.unobserve(bar);
        }
      });
    }, { threshold: 0.3 });
    bars.forEach(function (bar) {
      bar.style.width = '0%';
      observer.observe(bar);
    });
  }
});
