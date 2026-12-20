---
layout: "page"
date: "2026-12-20"
changefreq: "yearly"
translation_key: "about"
name: "Larchwood"
author: "SSG Theme Suite"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
schema: "page"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-ecommerce"
theme_colour: "#24432f"
currency: "GBP"
footer_note: "Larchwood is a fictional furniture and homeware shop. Its pieces, prices, stock and policies are samples, and nothing on this site is for sale."
locale_path: "/ecommerce/"
base_path: "/ecommerce/"
en_current: " aria-current=\"true\""
fr_current: ""
label_home: "Larchwood home"
label_home_short: "Home"
label_menu: "Menu"
label_nav: "Shop by category"
label_langs: "Language"
label_theme: "Change colour theme"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_theme_system: "System"
label_skip: "Skip to main content"
label_crumbs: "Breadcrumb"
label_demo_content: "Demonstration content."
nav_shop: "Shop all"
nav_shop_long: "All pieces"
cat_seating: "Seating"
cat_desks: "Desks"
cat_lighting: "Lighting"
cat_decor: "Decor"
label_footer_shop: "Shop"
label_footer_help: "Help"
label_footer_theme: "This theme"
nav_delivery: "Delivery"
nav_returns: "Returns"
nav_warranty: "Warranty"
nav_size: "Size guide"
nav_care: "Materials and care"
nav_contact: "Contact"
nav_about: "About the theme"
slug_shop: "shop"
slug_delivery: "delivery"
slug_returns: "returns"
slug_warranty: "warranty"
slug_size: "size-guide"
slug_care: "materials-and-care"
slug_contact: "contact"
slug_about: "about"
slug_made_with: "made-with-static-site-generator"
foot_made_with: "Made with Static Site Generator"
label_basket_button: "Basket"
label_basket_none: "empty"
label_basket_title: "Your basket"
label_basket_close: "Close basket"
label_basket_demo: "Sample store: nothing is sold, charged or sent. The basket is kept in this browser only."
label_basket_empty: "Your basket is empty."
label_basket_subtotal: "Subtotal"
label_basket_note: "VAT included. Delivery is priced by postcode at checkout, and this demo has no checkout."
label_basket_continue: "Continue shopping"
label_basket_delivery: "Delivery costs"
label_basket_remove: "Remove"
label_basket_less: "One fewer"
label_basket_more: "One more"
label_basket_count_one: "1 item"
label_basket_count_many: "{n} items"
label_basket_added: "Added to your basket: {name}."
title: "About the Ecommerce storefront theme | Larchwood"
description: "What the Ecommerce theme includes, how its filters and demo basket work without a server, and how to replace the Larchwood sample shop."
eyebrow: "About the theme"
headline: "About this theme"
lead: "Ecommerce is a storefront theme for small furniture and homeware shops. Larchwood is its fictional sample."
crumb_name: "About this theme"
crumb_home_rel: ""
---

## What it includes

A home page, a filtered collection, six product pages, a demo basket, a size
guide, a materials and care guide, and delivery, returns, warranty and
contact pages, in English and French.

## Filters without a server

The collection filters are plain links and radio buttons. Category links
use the address fragment, so the header's Seating link opens the
collection already filtered; material and price use radio buttons. The
filtering itself is CSS, so it works with JavaScript turned off. With
JavaScript on, a short script adds the live count of matching pieces.

## A basket that sells nothing

The basket is a popover that keeps its lines in this browser's local
storage. It never sends data anywhere, and every view of it says that the
shop is a sample. Connect your own checkout before you take real orders.

## Structured data

Each product page describes its piece as a schema.org `Product` with an
`Offer`, shipping details and a return policy, using the sample prices.
There is no `aggregateRating`: the sample reviews are labelled as invented
and are not marked up as reviews.

## Fast pages

Photographs come in three widths with their sizes set, so the page does not
shift as they load. The home and product photographs load first; the rest
wait until they are near the screen.

## Make it yours

Replace the pieces in `content/shop/`, the cards in `content/shop.md` and the
home page fields, then rewrite the delivery, returns and warranty pages with
your own terms. The colour pairs are checked at WCAG AAA by the gallery's
contrast gate.
