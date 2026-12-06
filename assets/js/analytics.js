/*
 * アクセス解析（GoatCounter）
 *
 * - Cookie を使わず、個人を特定しないアクセス解析サービス GoatCounter を読み込む。
 * - 下の GOATCOUNTER_CODE に GoatCounter で登録したコード（xxx.goatcounter.com の xxx）を
 *   入れると計測が始まる。空欄のあいだは何も読み込まず、何も送信しない。
 * - ページビューに加えて、次の操作を「イベント」として記録する。
 *     download/<パス>        PDF・BibTeX・RIS などのダウンロード
 *     outbound/<ホスト/パス>  外部サイト（DOI、J-GLOBAL、researchmap など）へのリンク
 *     cite-bib/<業績ID>       個別業績の BibTeX 取得
 *     cite-ris/<業績ID>       個別業績の RIS 取得
 *     copy-apa/<業績ID>       APA 形式の引用コピー
 *     abstract/<業績ID>       Abstract の展開
 * - 自分の閲覧を除外するには、各ブラウザで一度
 *   https://kiyokazusato.github.io/#toggle-goatcounter を開く（もう一度開くと解除）。
 */
(function () {
  'use strict';

  var GOATCOUNTER_CODE = '';  // 例：'kiyokazusato'

  if (!GOATCOUNTER_CODE) return;
  var host = location.hostname;
  if (host === 'localhost' || host === '127.0.0.1' || location.protocol === 'file:') return;

  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://gc.zgo.at/count.js';
  s.setAttribute('data-goatcounter', 'https://' + GOATCOUNTER_CODE + '.goatcounter.com/count');
  document.head.appendChild(s);

  function send(path, title) {
    var gc = window.goatcounter;
    if (gc && typeof gc.count === 'function') {
      gc.count({ path: path, title: title || path, event: true });
    }
  }

  function idFrom(str, prefix) {
    return (str || '').replace(prefix, '') || 'unknown';
  }

  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || !t.closest) return;

    var cite = t.closest('[data-cite]');
    if (cite) {
      var kind = cite.getAttribute('data-cite') === 'ris' ? 'ris' : 'bib';
      send('cite-' + kind + '/' + idFrom(cite.getAttribute('data-src'), /^(bib|ris)-/), 'Cite ' + kind.toUpperCase());
      return;
    }
    var cp = t.closest('[data-copy]');
    if (cp) {
      send('copy-apa/' + idFrom(cp.getAttribute('data-copy'), /^apa-/), 'Copy APA');
      return;
    }
    var abs = t.closest('[data-toggle-abs]');
    if (abs) {
      if (abs.getAttribute('aria-expanded') !== 'true') {  // 開くときだけ数える
        send('abstract/' + idFrom(abs.getAttribute('aria-controls'), /^ft-abs-/), 'Abstract');
      }
      return;
    }

    var a = t.closest('a[href]');
    if (!a) return;
    var url;
    try { url = new URL(a.getAttribute('href'), location.href); } catch (err) { return; }
    if (url.protocol === 'mailto:') { send('outbound/mailto', 'Email'); return; }
    if (url.protocol !== 'http:' && url.protocol !== 'https:') return;

    if (url.hostname !== location.hostname) {
      send('outbound/' + url.hostname + url.pathname, (a.textContent || '').trim().slice(0, 80));
    } else if (a.hasAttribute('download') || /\.(pdf|bib|ris|zip|csv|xlsx|docx|pptx)$/i.test(url.pathname)) {
      send('download' + url.pathname, (a.textContent || '').trim().slice(0, 80));
    }
  }, true);

  // 計測中であることをフッターに明記する
  document.addEventListener('DOMContentLoaded', function () {
    var fb = document.querySelector('.footer-bottom');
    if (!fb) return;
    var note = document.createElement('span');
    note.className = 'analytics-note';
    note.textContent = '本サイトは Cookie を使用しないアクセス解析（GoatCounter）で閲覧数を集計しています。';
    fb.appendChild(note);
  });
})();
