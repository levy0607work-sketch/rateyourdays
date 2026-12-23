#!/bin/sh
# $1 = source html, $2 = output html, $3 = title suffix
sed -e 's#^const siteNow = () => new Date(Date.now() + (SITE_OFF + new Date().getTimezoneOffset()) \* 60000);#const siteNow = () => { const d = new Date(Date.now() + (SITE_OFF + new Date().getTimezoneOffset()) * 60000); d.setFullYear(2027, 2, 22); return d; };#' \
    -e "s#^const RKEY = 'ryd-votes';#const RKEY = 'ryd-votes-test-' + Date.now(); // preview only: fresh 2 tries on every reload#" \
    -e "s#<title>\(.*\)</title>#<title>\1 – preview 22/3</title>#" "$1" > "$2"
