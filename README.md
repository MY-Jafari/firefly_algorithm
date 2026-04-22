<div align="center">
  <h1>الگوریتم کرم‌شب‌تاب (Firefly Algorithm)</h1>
</div>

<br>
<div style="text-align: center;">
  <img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTPWCY11ylNo3ogxspvg_8ic2lqDhEbwoFB3Q&s" alt="Firefly Logo">
</div>



## معرفی
الگوریتم کرم‌شب‌تاب یک روش بهینه‌سازی الهام‌گرفته از رفتار طبیعی کرم‌های شب‌تاب است که برای حل مسائل بهینه‌سازی پیوسته کاربرد دارد. این الگوریتم با شبیه‌سازی جذب نوری و حرکت کرم‌ها به سوی نقاط روشن‌تر، به دنبال یافتن بهترین جواب برای تابع هدف می‌گردد.

---

## ویژگی‌های کلی برنامه
- پیاده‌سازی الگوریتم کرم‌شب‌تاب به صورت عمومی برای مسائل چندبعدی
- تعریف تابع هدف قابل تغییر (در اینجا مجموع مربعات متغیرها)
- قابلیت تنظیم تعداد کرم‌ها، ابعاد مسئله، پارامترهای الگوریتم و محدوده متغیرها
- ترسیم نمودار همگرایی بهترین مقدار تابع هدف در طول تکرارها

---

## کتابخانه‌های مورد نیاز
- `numpy` برای محاسبات عددی و آرایه‌ها
- `matplotlib` برای رسم نمودار و نمایش روند همگرایی

---

## نحوه استفاده
1. تابع هدف را مطابق مسئله خود تغییر دهید.
2. پارامترهای الگوریتم مانند تعداد کرم‌ها (`num_fireflies`)، ابعاد (`dimensions`)، تعداد تکرار (`max_iter`)، و محدوده متغیرها را تنظیم کنید.
3. تابع `firefly_algorithm` را اجرا کنید تا بهترین جواب و نمودار همگرایی نمایش داده شود.

---

## خلاصه عملکرد
الگوریتم به صورت تکراری کرم‌ها را به سمت کرم‌های روشن‌تر حرکت می‌دهد و با کاهش فاصله و افزایش جذابیت، به سمت نقاط بهینه نزدیک می‌شود. در نهایت بهترین جواب یافت شده و نمودار روند بهبود آن نمایش داده می‌شود.

---

# Firefly Algorithm

## Introduction
The Firefly Algorithm is a nature-inspired optimization method based on the flashing behavior of fireflies. It is designed to solve continuous optimization problems by simulating the attraction of fireflies towards brighter ones, aiming to find the optimal solution to an objective function.

---

## General Features
- Generic implementation of the Firefly Algorithm for multi-dimensional problems
- Customizable objective function (here, sum of squares)
- Adjustable parameters including number of fireflies, problem dimensions, algorithm parameters, and variable bounds
- Visualization of convergence progress via plotting the best objective value over iterations

---

## Required Libraries
- `numpy` for numerical computations and array handling
- `matplotlib` for plotting and visualization of convergence

---

## Usage
1. Modify the objective function to suit your specific problem.
2. Configure algorithm parameters such as `num_fireflies`, `dimensions`, `max_iter`, and variable bounds.
3. Run the `firefly_algorithm` function to obtain the best solution and see the convergence plot.

---

## Summary of Operation
The algorithm iteratively moves fireflies towards brighter ones, increasing attractiveness as distance decreases. This process guides the population towards optimal areas of the search space. Finally, the best-found solution and its convergence graph are presented.
