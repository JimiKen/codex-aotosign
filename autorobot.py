import sys
import traceback
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import os
import cv2
import numpy as np
from PIL import Image, ImageTk
import easyocr
import fitz  # PyMuPDF - 用于PDF解析

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from datetime import datetime
import time
from PIL import Image
import base64, io



class AutoRobotGUI:
    def __init__(self, root):
        self.root = root
        self.current_language = "zh"  # Default language: Chinese
        
        # Language dictionary for bilingual support
        self.languages = {
            "zh": {
                "title": "E-Meterai 自动化工具",
                "start": "开始运行",
                "pause": "暂停",
                "stop": "停止运行",
                "account_config": "账号配置",
                "delay_config": "延时配置", 
                "execution_control": "执行控制",
                "run_log": "运行日志",
                "login_account": "登录账号:",
                "login_password": "登录密码:",
                "pin_code": "PIN码:",
                "stamp_x": "印章X坐标:",
                "stamp_y": "印章Y坐标:",
                "auto_captcha": "自动识别验证码:",
                "auto_text_locate": "文字识别自动定位:",
                "search_text": "搜索目标文字:",
                "auto_red_locate": "红点自动识别定位:",
                "red_tolerance": "红色检测容差(0-50):",
                "red_radius": "红点检测半径(像素):",
                "save_config": "保存配置",
                "test_text_detect": "测试文字识别",
                "test_red_detect": "测试红点检测",
                "save_delay_config": "保存延时配置",
                "reset_defaults": "重置为默认值",
                "test_stamp_delay": "测试印章延时",
                "language": "语言/Language:",
                "chinese": "中文",
                "english": "English",
                "text_detect_result": "文字识别结果",
                "red_detect_result": "红点检测结果", 
                "test_error": "测试错误",
                "detect_result": "检测结果",
                "pdf_red_detect_result": "PDF红点检测结果",
                "canvas_red_detect_result": "Canvas红点检测结果",
                "step1_title": "步骤一：网站访问与登录",
                "step2_title": "步骤二：文件上传处理",
                "step3_title": "步骤三：印章定位与移动",
                "step4_title": "步骤四：支付确认与PIN输入",
                "step5_title": "步骤五：下载与文件处理",
                "page_load_delay": "页面加载等待时间(秒)",
                "popup_close_delay": "弹窗关闭等待时间(秒)",
                "login_wait_delay": "登录确认最大等待时间(秒)",
                "after_login_delay": "登录后等待时间(秒)",
                "file_upload_delay": "文件上传等待时间(秒)",
                "stamp_move_delay": "印章移动后等待时间(秒)",
                "payment_confirm_delay": "支付确认等待时间(秒)",
                "pin_input_delay": "PIN输入间隔时间(秒)",
                "download_wait_delay": "下载等待时间(秒)",
                "between_files_delay": "文件处理间隔时间(秒)",
                "text_found_msg": "已找到目标文字",
                "coordinates_msg": "坐标",
                "auto_click_msg": "是否自动点击此位置？",
                "text_not_found_msg": "未找到目标文字",
                "check_text_msg": "请检查：\n1. 搜索文字是否正确\n2. 页面是否已完全加载\n3. 目标文字是否存在于当前页面",
                "text_detect_error_msg": "文字识别测试出错",
                "red_dot_found_msg": "已检测到红点",
                "red_not_found_msg": "未检测到红点\n请检查：\n1. 页面中是否有红点标记\n2. 红点是否足够清晰\n3. 调整检测容差和半径参数",
                "red_detect_error_msg": "红点检测测试出错",
                "pdf_red_found_msg": "在PDF中检测到红点",
                "pdf_red_not_found_msg": "未在所选PDF中检测到红点\n请检查：\n1. PDF是否包含红点标记\n2. 调整红色检测容差和检测半径参数",
                "canvas_red_found_msg": "在Canvas中检测到红点",
                "canvas_red_not_found_msg": "未在Canvas中检测到红点\n请检查：\n1. 页面中是否有Canvas元素\n2. Canvas中是否包含红点\n3. 调整检测参数",
                "canvas_red_error_msg": "Canvas红点检测测试失败",
                "step_control": "步骤控制",
                "step_read_config": "读取账号配置",
                "step_start_browser": "启动浏览器并访问网站", 
                "step_close_popup": "关闭首页弹窗",
                "step_enter_login": "进入登录页",
                "step_login_account": "登录账号",
                "step_close_login_popup": "登录后关闭弹窗",
                "step_process_files": "处理PDF文件",
                "step_click_pembubuhan": "├─ 点击PEMBUBUHAN",
                "step_upload_pdf": "├─ 上传PDF",
                "step_input_date": "├─ 输入日期", 
                "step_input_doc_number": "├─ 输入文档编号",
                "step_select_doc_type": "├─ 选择文档类型",
                "step_click_last_page": "├─ 点击最后一页",
                "step_move_stamp": "├─ 移动印章",
                "step_click_bubuhkan": "├─ 点击贴印章",
                "step_input_pin": "├─ 输入PIN",
                "step_confirm_pin": "├─ 确认PIN", 
                "step_download_file": "├─ 下载已贴花文件",
                "step_close_tips_popup": "└─ 关闭提示弹窗",
                "enable_all": "启用全部",
                "disable_all": "禁用全部",
                "save_settings": "保存设置",
                "selector_config": "元素选择器配置",
                "website_config": "网站配置",
                "popup_related": "弹窗相关",
                "login_related": "登录相关",
                "file_upload": "文件上传",
                "stamp_operation": "印章操作",
                "pin_download": "PIN和下载",
                "save_selector_config": "保存选择器配置",
                "test_selectors": "测试选择器"
            },
            "en": {
                "title": "E-Meterai Automation Tool",
                "start": "Start",
                "pause": "Pause", 
                "stop": "Stop",
                "account_config": "Account Config",
                "delay_config": "Delay Config",
                "execution_control": "Execution Control", 
                "run_log": "Run Log",
                "login_account": "Login Account:",
                "login_password": "Login Password:",
                "pin_code": "PIN Code:",
                "stamp_x": "Stamp X Coordinate:",
                "stamp_y": "Stamp Y Coordinate:",
                "auto_captcha": "Auto Captcha Recognition:",
                "auto_text_locate": "Auto Text Locate:",
                "search_text": "Search Target Text:",
                "auto_red_locate": "Auto Red Dot Locate:",
                "red_tolerance": "Red Detection Tolerance(0-50):",
                "red_radius": "Red Dot Detection Radius(pixels):",
                "save_config": "Save Config",
                "test_text_detect": "Test Text Detection",
                "test_red_detect": "Test Red Detection",
                "save_delay_config": "Save Delay Config", 
                "reset_defaults": "Reset to Defaults",
                "test_stamp_delay": "Test Stamp Delay",
                "language": "Language/语言:",
                "chinese": "中文",
                "english": "English",
                "text_detect_result": "Text Detection Result",
                "red_detect_result": "Red Dot Detection Result",
                "test_error": "Test Error", 
                "detect_result": "Detection Result",
                "pdf_red_detect_result": "PDF Red Dot Detection Result",
                "canvas_red_detect_result": "Canvas Red Dot Detection Result",
                "step1_title": "Step 1: Website Access & Login",
                "step2_title": "Step 2: File Upload Processing",
                "step3_title": "Step 3: Stamp Positioning & Movement",
                "step4_title": "Step 4: Payment Confirmation & PIN Input",
                "step5_title": "Step 5: Download & File Processing",
                "page_load_delay": "Page Load Wait Time(seconds)",
                "popup_close_delay": "Popup Close Wait Time(seconds)",
                "login_wait_delay": "Login Confirmation Max Wait Time(seconds)",
                "after_login_delay": "After Login Wait Time(seconds)",
                "file_upload_delay": "File Upload Wait Time(seconds)",
                "stamp_move_delay": "After Stamp Movement Wait Time(seconds)",
                "payment_confirm_delay": "Payment Confirmation Wait Time(seconds)",
                "pin_input_delay": "PIN Input Interval Time(seconds)",
                "download_wait_delay": "Download Wait Time(seconds)",
                "between_files_delay": "File Processing Interval Time(seconds)",
                "text_found_msg": "Target text found",
                "coordinates_msg": "Coordinates",
                "auto_click_msg": "Auto click this location?",
                "text_not_found_msg": "Target text not found",
                "check_text_msg": "Please check:\n1. Is the search text correct\n2. Is the page fully loaded\n3. Does the target text exist on current page",
                "text_detect_error_msg": "Text detection test error",
                "red_dot_found_msg": "Red dot detected",
                "red_not_found_msg": "Red dot not detected\nPlease check:\n1. Are there red dot markers on the page\n2. Is the red dot clear enough\n3. Adjust detection tolerance and radius parameters",
                "red_detect_error_msg": "Red dot detection test error",
                "pdf_red_found_msg": "Red dot detected in PDF",
                "pdf_red_not_found_msg": "Red dot not detected in selected PDF\nPlease check:\n1. Does the PDF contain red dot markers\n2. Adjust red detection tolerance and radius parameters",
                "canvas_red_found_msg": "Red dot detected in Canvas",
                "canvas_red_not_found_msg": "Red dot not detected in Canvas\nPlease check:\n1. Are there Canvas elements on the page\n2. Does the Canvas contain red dots\n3. Adjust detection parameters",
                "canvas_red_error_msg": "Canvas red dot detection test failed",
                "step_control": "Step Control",
                "step_read_config": "Read Account Configuration",
                "step_start_browser": "Start Browser and Access Website",
                "step_close_popup": "Close Homepage Popup", 
                "step_enter_login": "Enter Login Page",
                "step_login_account": "Login Account",
                "step_close_login_popup": "Close Login Popup",
                "step_process_files": "Process PDF Files",
                "step_click_pembubuhan": "├─ Click PEMBUBUHAN",
                "step_upload_pdf": "├─ Upload PDF",
                "step_input_date": "├─ Input Date",
                "step_input_doc_number": "├─ Input Document Number", 
                "step_select_doc_type": "├─ Select Document Type",
                "step_click_last_page": "├─ Click Last Page",
                "step_move_stamp": "├─ Move Stamp",
                "step_click_bubuhkan": "├─ Click Stamp Button",
                "step_input_pin": "├─ Input PIN",
                "step_confirm_pin": "├─ Confirm PIN",
                "step_download_file": "├─ Download Stamped File",
                "step_close_tips_popup": "└─ Close Tips Popup",
                "enable_all": "Enable All",
                "disable_all": "Disable All", 
                "save_settings": "Save Settings",
                "selector_config": "Element Selector Configuration",
                "website_config": "Website Configuration",
                "popup_related": "Popup Related",
                "login_related": "Login Related", 
                "file_upload": "File Upload",
                "stamp_operation": "Stamp Operation",
                "pin_download": "PIN and Download",
                "save_selector_config": "Save Selector Configuration",
                "test_selectors": "Test Selectors"
            }
        }
        
        self.root.title(self.get_text("title"))
        self.root.geometry("800x600")
        
        self.driver = None
        self.config = {}
        self.is_paused = False
        self.delays = {
            "page_load": 5,
            "popup_close": 3,
            "login_wait": 90,
            "after_login": 5,
            "file_upload": 10,
            "stamp_move": 1.0,
            "payment_confirm": 60,
            "pin_input": 0.2,
            "download_wait": 15,
            "between_files": 2
        }
        
        # 步骤控制配置
        self.steps = {
            "read_config": {"enabled": True, "name": "读取账号配置"},
            "start_browser": {"enabled": True, "name": "启动浏览器并访问网站"},
            "close_popup": {"enabled": True, "name": "关闭首页弹窗"},
            "enter_login": {"enabled": True, "name": "进入登录页"},
            "login_account": {"enabled": True, "name": "登录账号"},
            "close_login_popup": {"enabled": True, "name": "登录后关闭弹窗"},
            "process_files": {"enabled": True, "name": "处理PDF文件"},
            "click_pembubuhan": {"enabled": True, "name": "点击PEMBUBUHAN"},
            "upload_pdf": {"enabled": True, "name": "上传PDF"},
            "input_date": {"enabled": True, "name": "输入日期"},
            "input_doc_number": {"enabled": True, "name": "输入文档编号"},
            "select_doc_type": {"enabled": True, "name": "选择文档类型"},
            "click_last_page": {"enabled": True, "name": "点击最后一页"},
            "move_stamp": {"enabled": True, "name": "移动印章"},
            "click_bubuhkan": {"enabled": True, "name": "点击贴印章"},
            "input_pin": {"enabled": True, "name": "输入PIN"},
            "confirm_pin": {"enabled": True, "name": "确认PIN"},
            "download_file": {"enabled": True, "name": "下载已贴花文件"},
            "close_tips_popup": {"enabled": True, "name": "关闭提示弹窗"}
        }
        
        # 元素选择器配置
        self.selectors = {
            "website_url": "https://e-meterai.co.id/",
            "popup_close": ".close",
            "login_button": ".rn-button-style--2",
            "username_input": "#user",
            "password_input": "#password",
            "captcha_input": "#user_captcha_input",
            "captcha_canvas": "#canv",
            "submit_login": "//button[@type='submit' and contains(text(), 'Log In')]",
            "modal_close": "button.close",
            "pembubuhan_button": "button.my-other-step",
            "file_input": "input[type='file']",
            "date_input": "#tgldoc",
            "doc_number_input": "input[placeholder*='nomor dokumen']",
            "doc_type_dropdown": "div.css-yk16xz-control",
            "doc_type_option": "//div[contains(text(), 'Dokumen Transaksi')]",
            "last_button": "//button[@class='btn' and normalize-space(text())='Last']",
            "stamp_element": "#resize-drag",
            "bubuhkan_button": "//button[contains(text(), 'Bubuhkan e-Meterai')]",
            "confirm_yes_button": "//button[contains(text(), 'Ya')]",
            "pin_inputs": "input.pincode-input-text",
            "continue_button": "//button[text()='Lanjutkan']",
            "download_button": "//button[contains(text(), 'UNDUH')]"
        }
        
        self.setup_ui()
        self.load_config()
        self.update_gui_from_config()
        
    def get_text(self, key):
        """获取当前语言的文本"""
        return self.languages[self.current_language].get(key, key)
    
    def switch_language(self):
        """切换语言"""
        self.current_language = "en" if self.current_language == "zh" else "zh"
        self.root.title(self.get_text("title"))
        self.refresh_ui()
    
    def refresh_ui(self):
        """刷新UI界面以应用新语言，保留用户输入的数据"""
        # 保存当前输入的数据
        current_data = {}
        try:
            current_data = {
                'account': self.account_var.get() if hasattr(self, 'account_var') else '',
                'password': self.password_var.get() if hasattr(self, 'password_var') else '',
                'pin': self.pin_var.get() if hasattr(self, 'pin_var') else '',
                'stamp_x': self.stamp_x_var.get() if hasattr(self, 'stamp_x_var') else '400',
                'stamp_y': self.stamp_y_var.get() if hasattr(self, 'stamp_y_var') else '400',
                'auto_captcha': self.auto_captcha_var.get() if hasattr(self, 'auto_captcha_var') else True,
                'auto_text_detect': self.auto_text_detect_var.get() if hasattr(self, 'auto_text_detect_var') else False,
                'search_text': self.search_text_var.get() if hasattr(self, 'search_text_var') else 'meterai',
                'auto_red_detect': self.auto_red_detect_var.get() if hasattr(self, 'auto_red_detect_var') else False,
                'red_tolerance': self.red_tolerance_var.get() if hasattr(self, 'red_tolerance_var') else '20',
                'red_detection_radius': self.red_detection_radius_var.get() if hasattr(self, 'red_detection_radius_var') else '5'
            }
            
            # 保存延时配置数据
            delay_data = {}
            if hasattr(self, 'delay_vars'):
                for key, var in self.delay_vars.items():
                    delay_data[key] = var.get()
            
        except:
            pass  # 如果获取数据失败，使用默认值
        
        # 重新创建UI
        for widget in self.root.winfo_children():
            widget.destroy()
        self.setup_ui()
        
        # 恢复保存的数据
        try:
            if hasattr(self, 'account_var'):
                self.account_var.set(current_data.get('account', ''))
            if hasattr(self, 'password_var'):
                self.password_var.set(current_data.get('password', ''))
            if hasattr(self, 'pin_var'):
                self.pin_var.set(current_data.get('pin', ''))
            if hasattr(self, 'stamp_x_var'):
                self.stamp_x_var.set(current_data.get('stamp_x', '400'))
            if hasattr(self, 'stamp_y_var'):
                self.stamp_y_var.set(current_data.get('stamp_y', '400'))
            if hasattr(self, 'auto_captcha_var'):
                self.auto_captcha_var.set(current_data.get('auto_captcha', True))
            if hasattr(self, 'auto_text_detect_var'):
                self.auto_text_detect_var.set(current_data.get('auto_text_detect', False))
            if hasattr(self, 'search_text_var'):
                self.search_text_var.set(current_data.get('search_text', 'meterai'))
            if hasattr(self, 'auto_red_detect_var'):
                self.auto_red_detect_var.set(current_data.get('auto_red_detect', False))
            if hasattr(self, 'red_tolerance_var'):
                self.red_tolerance_var.set(current_data.get('red_tolerance', '20'))
            if hasattr(self, 'red_detection_radius_var'):
                self.red_detection_radius_var.set(current_data.get('red_detection_radius', '5'))
            
            # 恢复延时配置数据
            if hasattr(self, 'delay_vars') and delay_data:
                for key, value in delay_data.items():
                    if key in self.delay_vars:
                        self.delay_vars[key].set(value)
            
        except:
            pass  # 如果恢复数据失败，使用默认值
    
    def is_window_active(self):
        """检查GUI窗口是否仍然活跃"""
        try:
            return self.root and self.root.winfo_exists()
        except tk.TclError:
            return False


    def submit_login_in_same_form_step(self, timeout=8, retries=3):
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.common.exceptions import StaleElementReferenceException

        try:
            self.log_message("🔍 以验证码输入框为锚点，定位其所属表单…")
            captcha_sel = self.selectors.get("captcha_input", "#user_captcha_input")

            # 1) 保证验证码输入框可见
            captcha_el = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, captcha_sel))
            )
            try:
                self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", captcha_el)
            except Exception:
                pass

            # 2) 向上找到最近的 form
            form_el = self.driver.execute_script("return arguments[0].closest('form');", captcha_el)
            if not form_el:
                self.log_message("⛔ 未找到包含验证码输入框的 <form>")
                return False

            # 3) 点击提交（循环重试，防 stale）
            for attempt in range(1, retries + 1):
                try:
                    # [FIX] 每次循环都重新获取按钮，防引用过期
                    submit_btn = None
                    for css in ("button[type='submit']", "input[type='submit']"):
                        try:
                            submit_btn = form_el.find_element(By.CSS_SELECTOR, css)
                            if submit_btn:
                                break
                        except Exception:
                            continue
                    if not submit_btn:
                        self.log_message("⚠️ 表单内未发现提交按钮，改用 requestSubmit 兜底")
                        raise Exception("no submit button")

                    # 4) 若被禁用或带禁用类，直接返回 False
                    classes = (submit_btn.get_attribute("class") or "")
                    if submit_btn.get_attribute("disabled") or ("style-button-form-disabled" in classes):
                        self.log_message("⛔ 登录按钮处于禁用状态（可能必填项/验证码未满足）")
                        return False

                    # [FIX] 临时禁用常见遮罩点击拦截
                    try:
                        self.driver.execute_script("""
                            document.querySelectorAll('.swal-overlay,.modal-backdrop,.loading_overlay_wrapper')
                                    .forEach(el=>{ try{ el.style.pointerEvents='none'; }catch(e){} });
                        """)
                    except Exception:
                        pass

                    # 滚动到按钮
                    try:
                        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", submit_btn)
                    except Exception:
                        pass

                    # [FIX] 用按钮自身状态判断可点（而不是等 "."）
                    try:
                        WebDriverWait(self.driver, 2).until(
                            lambda d: submit_btn.is_displayed() and submit_btn.is_enabled()
                        )
                    except Exception:
                        pass

                    # 点击；失败则 JS 兜底
                    try:
                        self.log_message(f"✅ 尝试点击表单内登录按钮（第 {attempt}/{retries} 次）…")
                        submit_btn.click()
                    except Exception:
                        self.log_message("⚠️ 常规点击受阻，尝试 JS 兜底点击")
                        self.driver.execute_script("arguments[0].click();", submit_btn)

                    self.log_message("✅ 已点击表单内登录按钮，等待结果…")
                    return True

                except StaleElementReferenceException:
                    # [FIX] 元素 stale，下一轮重新获取
                    self.log_message("♻️ 按钮引用已失效（stale），重新获取后再试…")
                    continue
                except Exception as e:
                    self.log_message(f"⚠️ 点击异常：{e}；尝试兜底提交…")
                    # [FIX] 兜底：直接提交 form（不依赖点击命中）
                    try:
                        ok = self.driver.execute_script("""
                            const f = arguments[0];
                            if (!f) return false;
                            if (typeof f.requestSubmit === 'function') { f.requestSubmit(); return true; }
                            f.dispatchEvent(new Event('submit', {bubbles:true, cancelable:true}));
                            f.submit(); 
                            return true;
                        """, form_el)
                        if ok:
                            self.log_message("✅ 已使用 requestSubmit()/submit() 兜底提交")
                            return True
                    except Exception as ee:
                        self.log_message(f"❌ 兜底提交失败：{ee}")

            self.log_message("⛔ 多次尝试仍未能提交登录")
            return False

        except Exception as e:
            self.log_message(f"❌ 提交登录失败：{e}")
            try:
                self.driver.save_screenshot("submit_login_in_form_error.png")
                self.log_message("💾 已保存错误截图: submit_login_in_form_error.png")
            except Exception:
                pass
            return False

        
    
    def preprocess_captcha_image(self, image):
        """对验证码图像进行预处理以提高OCR识别准确率"""
        try:
            from PIL import ImageEnhance, ImageFilter
            
            # 转换为RGB模式（如果不是的话）
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # 1. 放大图像（2-3倍）提高分辨率
            original_size = image.size
            scale_factor = 3
            new_size = (original_size[0] * scale_factor, original_size[1] * scale_factor)
            image = image.resize(new_size, Image.LANCZOS)
            self.log_message(f"✅ 图像放大 {scale_factor}倍: {new_size[0]}x{new_size[1]}")
            
            # 2. 转换为灰度图像
            image = image.convert('L')
            self.log_message("✅ 转换为灰度图像")
            
            # 3. 增强对比度
            enhancer = ImageEnhance.Contrast(image)
            image = enhancer.enhance(2.0)  # 增强对比度
            self.log_message("✅ 增强对比度 (2.0倍)")
            
            # 4. 锐化图像
            image = image.filter(ImageFilter.SHARPEN)
            self.log_message("✅ 图像锐化")
            
            # 5. 二值化处理（可选，有时会帮助识别）
            # 获取图像的像素数据
            import numpy as np
            img_array = np.array(image)
            
            # 使用自适应阈值进行二值化
            threshold = np.mean(img_array) - 10  # 稍微降低阈值
            binary_array = np.where(img_array > threshold, 255, 0)
            image = Image.fromarray(binary_array.astype('uint8'))
            self.log_message(f"✅ 二值化处理 (阈值: {threshold:.1f})")
            
            # 6. 去除噪点（形态学操作）
            # 简单的膨胀和腐蚀操作
            from scipy import ndimage
            img_array = np.array(image)
            
            # 腐蚀操作去除小噪点
            kernel = np.ones((2,2))
            img_array = ndimage.binary_erosion(img_array, kernel).astype(img_array.dtype) * 255
            
            # 膨胀操作恢复字符
            img_array = ndimage.binary_dilation(img_array, kernel).astype(img_array.dtype) * 255
            
            image = Image.fromarray(img_array.astype('uint8'))
            self.log_message("✅ 去除噪点处理")
            
            return image
            
        except Exception as e:
            self.log_message(f"⚠️ 图像预处理失败: {e}，使用原始图像")
            return image
            
    def safe_button_update(self, button, **kwargs):
        """安全地更新按钮状态"""
        try:
            if self.is_window_active():
                button.config(**kwargs)
        except tk.TclError:
            pass  # GUI已销毁，忽略更新
            
    def _try_standard_input(self, element, captcha_code):
        """尝试标准输入方式"""
        # 先点击聚焦
        element.click()
        self.safe_sleep(0.2)
        
        # 清空输入框
        element.clear()
        self.safe_sleep(0.2)
        
        # 逐字符输入
        for char in captcha_code:
            element.send_keys(char)
            self.safe_sleep(0.1)
        
        self.safe_sleep(0.5)
        current_value = element.get_attribute("value")
        self.log_message(f"📝 标准输入后值: '{current_value}'")
        return current_value == captcha_code


    def move_stamp_on_current_last_page_step(self):
        """
        前置条件：已 click_last_page，当前视图是“最后一页”。
        仅在当前页容器中查找主 Canvas → 使用原生像素检测红色区域 → 坐标换算（含scale）→ translate3d 闭环微调贴章。
        """
        import time, base64, traceback
        import numpy as np
        import cv2
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC

        wait_long  = self.delays.get("file_upload", 20)
        wait_short = 20

        def log(msg): self.log_message(msg)

        try:
            # ===== A) 获取“最后一页容器”，滚动至中央 =====
            page_container_sel = self.selectors.get(
                "current_page_container",
                ".react-pdf__Page--selected, .page.isSelected, .page.selected, .page[data-page-number], .react-pdf__Page"
            )
            page_container = WebDriverWait(self.driver, wait_long).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, page_container_sel))
            )
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", page_container)

            # ===== B) 在该页容器内只找“主Canvas”（过滤缩略图）=====
            get_canvas_js = """
            const root = arguments[0];
            const list = root.querySelectorAll('canvas, .react-pdf__Page__canvas, .canvasWrapper>canvas');
            let cand = [];
            for (const c of list) {
            const r = c.getBoundingClientRect();
            if (r.width > 200 && r.height > 200) cand.push(c);
            }
            return cand.length ? cand[cand.length-1] : null;
            """
            canvas = WebDriverWait(self.driver, wait_short).until(
                lambda d: d.execute_script(get_canvas_js, page_container)
            )
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", canvas)

            # ===== C) 等 Canvas 真“画好”：尺寸稳定 + 像素非近白 + 强制回流 =====
            def painted(drv):
                return drv.execute_script("""
                const c = arguments[0];
                if (!c || !c.width || !c.height) return false;
                const r1 = c.getBoundingClientRect();
                c.offsetHeight; // 强制回流
                const r2 = c.getBoundingClientRect();
                if (Math.abs(r1.width - r2.width) > 0.1 || Math.abs(r1.height - r2.height) > 0.1) return false;
                try{
                const ctx = c.getContext('2d');
                let hit = 0;
                const tries = 24;
                for (let i=0;i<tries;i++){
                    const x = Math.floor(Math.random()*c.width);
                    const y = Math.floor(Math.random()*c.height);
                    const p = ctx.getImageData(x,y,1,1).data;
                    // 非近白像素；且有alpha
                    if (p[3] > 0 && (p[0]+p[1]+p[2]) < 720) hit++;
                }
                return hit >= 2;
                }catch(e){ return true; }
                """, canvas)
            WebDriverWait(self.driver, wait_short).until(painted)

            # ===== D) 检测前：临时隐藏印章，避免覆盖红点 =====
            stamp_sel = self.selectors.get("stamp_element", "#resize-drag")
            old_vis = self.driver.execute_script("""
                const s = document.querySelector(arguments[0]);
                if (!s) return null;
                const ov = s.style.visibility;
                s.style.visibility = 'hidden';
                return ov === undefined ? null : ov;
            """, stamp_sel)

            try:
                # ===== E) 以“原生像素”获取图像：canvas.toDataURL('image/png') =====
                data_url = self.driver.execute_script("return arguments[0].toDataURL('image/png');", canvas)
                if not data_url or "base64," not in data_url:
                    log("❌ toDataURL 获取图像失败，放弃移动")
                    return False
                b64 = data_url.split(",", 1)[1]
                png = base64.b64decode(b64)
                img = cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR)
                if img is None:
                    log("❌ PNG 解码失败")
                    return False
                H, W = img.shape[:2]

                # —— 轻度平滑，辅助阈值稳定 —— 
                img_blur = cv2.GaussianBlur(img, (3,3), 0)
                hsv = cv2.cvtColor(img_blur, cv2.COLOR_BGR2HSV)

                # ===== F) 两阶段红色检测：先“下半页”，再“全页”（阈值更宽、小核保护小目标）=====
                def red_mask(hsv_img, tight=False):
                    if tight:
                        # 稍紧：饱和度/亮度门槛高一点
                        lower1, upper1 = (0, 90, 80), (10, 255, 255)
                        lower2, upper2 = (170, 90, 80), (180, 255, 255)
                    else:
                        # 稍宽：适配偏橙/偏暗/去饱和
                        lower1, upper1 = (0, 60, 50), (12, 255, 255)
                        lower2, upper2 = (168, 60, 50), (180, 255, 255)
                    m1 = cv2.inRange(hsv_img, np.array(lower1), np.array(upper1))
                    m2 = cv2.inRange(hsv_img, np.array(lower2), np.array(upper2))
                    m = cv2.bitwise_or(m1, m2)
                    return m

                def find_best_cnt(mask, prefer_bottom=True):
                    # 形态学：尽量保护小目标
                    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3,3))
                    m = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=1)
                    cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                    if not cnts: return None
                    def score(c):
                        x,y,w,h = cv2.boundingRect(c)
                        area = w*h
                        bottom = y + h
                        # 保持“越靠底越好”，兼顾面积；不过度偏向细长条（后续可能红点更小）
                        return (bottom if prefer_bottom else 0) * 10 + area
                    return max(cnts, key=score)

                # 阶段1：下半页
                mask1 = red_mask(hsv, tight=False)
                mask1_top = np.zeros_like(mask1); mask1_top[H//2:,:] = mask1[H//2:,:]
                cnt = find_best_cnt(mask1_top, prefer_bottom=True)

                # 阶段2（兜底）：全页 + 稍紧阈值，再找一次
                if cnt is None:
                    mask2 = red_mask(hsv, tight=True)
                    cnt = find_best_cnt(mask2, prefer_bottom=True)

                if cnt is None:
                    # 兜底：如果在“当前页容器”找不到红点，直接尝试“全局最后一个主Canvas”
                    log("⚠️ 当前页未检测到红色区域，尝试全局最后一页 Canvas …")
                    canv = self.driver.find_elements(By.CSS_SELECTOR, ".react-pdf__Page__canvas, canvas")
                    canv_big = []
                    for c in canv:
                        r = self.driver.execute_script("const R=arguments[0].getBoundingClientRect(); return {w:R.width,h:R.height};", c)
                        if r and r["w"] > 200 and r["h"] > 200:
                            canv_big.append(c)
                    if canv_big:
                        canvas = canv_big[-1]
                        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", canvas)
                        WebDriverWait(self.driver, wait_short).until(painted)
                        data_url = self.driver.execute_script("return arguments[0].toDataURL('image/png');", canvas)
                        b64 = data_url.split(",", 1)[1]
                        png = base64.b64decode(b64)
                        img = cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR)
                        H, W = img.shape[:2]
                        img_blur = cv2.GaussianBlur(img, (3,3), 0)
                        hsv = cv2.cvtColor(img_blur, cv2.COLOR_BGR2HSV)
                        mask1 = red_mask(hsv, tight=False)
                        mask1_top = np.zeros_like(mask1); mask1_top[H//2:,:] = mask1[H//2:,:]
                        cnt = find_best_cnt(mask1_top, prefer_bottom=True) or find_best_cnt(red_mask(hsv, tight=True), prefer_bottom=True)

                    if cnt is None:
                        log("❌ 未检测到红色区域")
                        return False

                x,y,w,h = cv2.boundingRect(cnt)
                cx_img, cy_img = x + w/2.0, y + h/2.0  # 原生像素（canvas.width/height坐标）

                # ===== G) 原生像素 → 视口CSS坐标 =====
                info = self.driver.execute_script("""
                    const c = arguments[0];
                    const r = c.getBoundingClientRect();
                    return {left:r.left, top:r.top, width:r.width, height:r.height, cwidth:c.width, cheight:c.height, dpr:window.devicePixelRatio||1};
                """, canvas)
                scale_x = float(info["width"])  / float(info["cwidth"]  or 1)
                scale_y = float(info["height"]) / float(info["cheight"] or 1)
                target_vx = float(info["left"]) + cx_img * scale_x
                target_vy = float(info["top"])  + cy_img * scale_y
                log(f"🎯 最后一页红块中心=原生像素({cx_img:.1f},{cy_img:.1f}) → 视口CSS({target_vx:.1f},{target_vy:.1f}) dpr={info['dpr']:.2f}")

            finally:
                # 恢复印章可见
                self.driver.execute_script("""
                    const s = document.querySelector(arguments[0]);
                    if (s) s.style.visibility = arguments[1] ?? '';
                """, stamp_sel, old_vis)

            # ===== H) 仅用 transform + translate3d 控位，带scale闭环微调（最多3轮）=====
            result = self.driver.execute_script("""
                const sel = arguments[0], targetVX = arguments[1], targetVY = arguments[2];
                const stamp = document.querySelector(sel);
                if (!stamp) return null;

                // 关闭过渡，避免测到中间帧
                const oldTrans = stamp.style.transition;
                stamp.style.transition = 'none';

                // 计算父容器的 scale（视口CSS / CSS像素）
                const op = stamp.offsetParent || document.documentElement;
                const r  = op.getBoundingClientRect();
                const ow = (op.offsetWidth  || r.width)  || 1;
                const oh = (op.offsetHeight || r.height) || 1;
                const sx = r.width/ow, sy = r.height/oh;

                function center(el){
                    const b = el.getBoundingClientRect();
                    return [b.left + b.width/2, b.top + b.height/2];
                }
                function getXY(el){
                    return {
                        x: parseFloat(el.dataset.x || '0'),
                        y: parseFloat(el.dataset.y || '0')
                    };
                }
                function setXY(el, x, y){
                    el.dataset.x = x.toFixed(3);
                    el.dataset.y = y.toFixed(3);
                    el.style.transform = `translate3d(${x}px, ${y}px, 0)`;
                    el.style.left = '';
                    el.style.top  = '';
                    // 强制回流，确保下一次读到稳定布局
                    void el.offsetHeight;
                }

                let {x:tx, y:ty} = getXY(stamp);
                let [cx, cy] = center(stamp);

                // 初次移动（按父级scale换算增量；不取整）
                let dxV = (targetVX - cx);
                let dyV = (targetVY - cy);
                tx += dxV / (sx || 1);
                ty += dyV / (sy || 1);
                setXY(stamp, tx, ty);

                // 闭环微调（最多3轮；阈值0.3px）
                let iter = 1;
                for (; iter <= 3; iter++){
                    [cx, cy] = center(stamp);
                    const ex = targetVX - cx;
                    const ey = targetVY - cy;
                    if (Math.hypot(ex, ey) <= 0.3) break;
                    tx += ex / (sx || 1);
                    ty += ey / (sy || 1);
                    setXY(stamp, tx, ty);
                }

                [cx, cy] = center(stamp);
                // 恢复过渡
                stamp.style.transition = oldTrans;

                return { sx, sy, fin_cx: cx, fin_cy: cy, tx, ty, iter };
            """, stamp_sel, target_vx, target_vy)

            if not result:
                log("❌ 未找到印章元素（检查 stamp_element 选择器）")
                return False

            log(
                f"🏁 结束中心=({result['fin_cx']:.3f},{result['fin_cy']:.3f}) | "
                f"有效scale=({result['sx']:.3f},{result['sy']:.3f}) | "
                f"transform=({result['tx']:.3f},{result['ty']:.3f}) | iter={result['iter']}"
            )

            # 轻等一帧，防界面还在抖动
            self.safe_sleep(self.delays.get("stamp_move", 0.2))
            return True

        except Exception as e:
            self.log_message(f"❌ move_stamp_on_current_last_page_step 失败: {e}")
            self.log_message(f"🔍 详细错误：{traceback.format_exc()}")
            return False

        
    def _try_javascript_input(self, element, captcha_code):
        """尝试JavaScript输入方式"""
        # 先聚焦元素
        self.driver.execute_script("arguments[0].focus();", element)
        
        # 清空并设置值
        self.driver.execute_script(f"""
            arguments[0].value = '';
            arguments[0].value = '{captcha_code}';
        """, element)
        
        # 触发多个事件确保页面响应
        self.driver.execute_script("""
            var events = ['focus', 'keydown', 'keypress', 'input', 'keyup', 'change', 'blur'];
            events.forEach(function(eventType) {
                var event = new Event(eventType, { bubbles: true, cancelable: true });
                arguments[0].dispatchEvent(event);
            });
        """, element)
        
        current_value = element.get_attribute("value")
        self.log_message(f"📝 JavaScript输入后值: '{current_value}'")
        return current_value == captcha_code
        
    def _try_click_input(self, element, captcha_code):
        """尝试点击后输入方式"""
        element.click()
        self.safe_sleep(0.5)
        element.clear()
        self.safe_sleep(0.5)
        element.send_keys(captcha_code)
        current_value = element.get_attribute("value")
        self.log_message(f"📝 点击输入后值: '{current_value}'")
        return current_value == captcha_code
        
    def _try_actions_input(self, element, captcha_code):
        """尝试使用Actions链输入方式"""
        from selenium.webdriver.common.action_chains import ActionChains
        from selenium.webdriver.common.keys import Keys
        
        actions = ActionChains(self.driver)
        actions.click(element).perform()
        self.safe_sleep(0.3)
        
        # 全选并删除现有内容
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        self.safe_sleep(0.2)
        actions.send_keys(Keys.DELETE).perform()
        self.safe_sleep(0.2)
        
        # 输入验证码
        actions.send_keys(captcha_code).perform()
        self.safe_sleep(0.5)
        
        current_value = element.get_attribute("value")
        self.log_message(f"📝 Actions输入后值: '{current_value}'")
        return current_value == captcha_code
        
    def setup_ui(self):
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 语言选择框架
        lang_frame = ttk.Frame(main_frame)
        lang_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(lang_frame, text=self.get_text("language")).pack(side=tk.LEFT, padx=5)
        lang_button = ttk.Button(lang_frame, text=self.get_text("chinese") if self.current_language == "zh" else self.get_text("english"), command=self.switch_language)
        lang_button.pack(side=tk.LEFT, padx=5)
        
        # 配置标签页
        notebook = ttk.Notebook(main_frame)
        notebook.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # 账号配置标签页
        config_frame = ttk.Frame(notebook)
        notebook.add(config_frame, text=self.get_text("account_config"))
        
        # 延时配置标签页
        delay_frame = ttk.Frame(notebook)
        notebook.add(delay_frame, text=self.get_text("delay_config"))
        
        # 执行控制标签页
        control_frame = ttk.Frame(notebook)
        notebook.add(control_frame, text=self.get_text("execution_control"))
        
        # 运行日志标签页
        log_frame = ttk.Frame(notebook)
        notebook.add(log_frame, text=self.get_text("run_log"))
        
        self.setup_config_tab(config_frame)
        self.setup_delay_tab(delay_frame)
        self.setup_control_tab(control_frame)
        self.setup_log_tab(log_frame)
        
        # 控制按钮
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=10)
        
        self.start_button = ttk.Button(button_frame, text=self.get_text("start"), command=self.start_automation)
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        self.pause_button = ttk.Button(button_frame, text=self.get_text("pause"), command=self.pause_automation, state=tk.DISABLED)
        self.pause_button.pack(side=tk.LEFT, padx=5)
        
        self.stop_button = ttk.Button(button_frame, text=self.get_text("stop"), command=self.stop_automation, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=5)
        
        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
    def setup_config_tab(self, parent):
        # 账号信息
        ttk.Label(parent, text=self.get_text("login_account")).grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.account_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.account_var, width=30).grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(parent, text=self.get_text("login_password")).grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.password_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.password_var, width=30).grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(parent, text=self.get_text("pin_code")).grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        self.pin_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.pin_var, width=30).grid(row=2, column=1, padx=5, pady=5)
        
        # 印章位置
        ttk.Label(parent, text=self.get_text("stamp_x")).grid(row=3, column=0, sticky=tk.W, padx=5, pady=5)
        self.stamp_x_var = tk.StringVar(value="400")
        ttk.Entry(parent, textvariable=self.stamp_x_var, width=30).grid(row=3, column=1, padx=5, pady=5)
        
        ttk.Label(parent, text=self.get_text("stamp_y")).grid(row=4, column=0, sticky=tk.W, padx=5, pady=5)
        self.stamp_y_var = tk.StringVar(value="400")
        ttk.Entry(parent, textvariable=self.stamp_y_var, width=30).grid(row=4, column=1, padx=5, pady=5)
        
        # 验证码识别设置
        ttk.Label(parent, text=self.get_text("auto_captcha")).grid(row=5, column=0, sticky=tk.W, padx=5, pady=5)
        self.auto_captcha_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(parent, variable=self.auto_captcha_var).grid(row=5, column=1, sticky=tk.W, padx=5, pady=5)
        
        # 文字识别自动定位设置
        ttk.Label(parent, text=self.get_text("auto_text_locate")).grid(row=6, column=0, sticky=tk.W, padx=5, pady=5)
        self.auto_text_detect_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(parent, variable=self.auto_text_detect_var).grid(row=6, column=1, sticky=tk.W, padx=5, pady=5)
        
        # 搜索目标文字
        ttk.Label(parent, text=self.get_text("search_text")).grid(row=7, column=0, sticky=tk.W, padx=5, pady=5)
        self.search_text_var = tk.StringVar(value="meterai")
        ttk.Entry(parent, textvariable=self.search_text_var, width=30).grid(row=7, column=1, padx=5, pady=5)
        
        # 红点自动识别设置
        ttk.Label(parent, text=self.get_text("auto_red_locate")).grid(row=8, column=0, sticky=tk.W, padx=5, pady=5)
        self.auto_red_detect_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(parent, variable=self.auto_red_detect_var).grid(row=8, column=1, sticky=tk.W, padx=5, pady=5)
        
        # 红色检测容差设置
        ttk.Label(parent, text=self.get_text("red_tolerance")).grid(row=9, column=0, sticky=tk.W, padx=5, pady=5)
        self.red_tolerance_var = tk.StringVar(value="20")
        ttk.Entry(parent, textvariable=self.red_tolerance_var, width=30).grid(row=9, column=1, padx=5, pady=5)
        
        # 红点检测半径
        ttk.Label(parent, text=self.get_text("red_radius")).grid(row=10, column=0, sticky=tk.W, padx=5, pady=5)
        self.red_detection_radius_var = tk.StringVar(value="5")
        ttk.Entry(parent, textvariable=self.red_detection_radius_var, width=30).grid(row=10, column=1, padx=5, pady=5)
        
        # 按钮框架
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=11, column=0, columnspan=2, pady=10)
        
        ttk.Button(button_frame, text=self.get_text("save_config"), command=self.save_config).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text=self.get_text("test_text_detect"), command=self.test_text_detection).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text=self.get_text("test_red_detect"), command=self.test_canvas_red_detection).pack(side=tk.LEFT, padx=5)
        
    def setup_delay_tab(self, parent):
        # 延时配置 - 按步骤分组
        delay_groups = [
            (self.get_text("step1_title"), {
                "page_load": "page_load_delay",
                "popup_close": "popup_close_delay",
                "login_wait": "login_wait_delay",
                "after_login": "after_login_delay"
            }),
            (self.get_text("step2_title"), {
                "file_upload": "file_upload_delay"
            }),
            (self.get_text("step3_title"), {
                "stamp_move": "stamp_move_delay"
            }),
            (self.get_text("step4_title"), {
                "payment_confirm": "payment_confirm_delay",
                "pin_input": "pin_input_delay"
            }),
            (self.get_text("step5_title"), {
                "download_wait": "download_wait_delay",
                "between_files": "between_files_delay"
            })
        ]
        
        self.delay_vars = {}
        row = 0
        
        for group_title, group_delays in delay_groups:
            # 添加步骤标题
            title_label = ttk.Label(parent, text=group_title, font=("Arial", 9, "bold"))
            title_label.grid(row=row, column=0, columnspan=3, sticky=tk.W, padx=5, pady=(8, 3))
            row += 1
            
            # 添加该步骤的延时配置项
            for key, label_key in group_delays.items():
                ttk.Label(parent, text=f"  {self.get_text(label_key)}", font=("Arial", 8)).grid(row=row, column=0, sticky=tk.W, padx=15, pady=1)
                self.delay_vars[key] = tk.StringVar(value=str(self.delays[key]))
                ttk.Entry(parent, textvariable=self.delay_vars[key], width=8).grid(row=row, column=1, padx=5, pady=1)
                row += 1
        
        # 按钮框架
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=row, column=0, columnspan=2, pady=15)
        
        ttk.Button(button_frame, text=self.get_text("save_delay_config"), command=self.save_delay_config).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text=self.get_text("reset_defaults"), command=self.reset_delays).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text=self.get_text("test_stamp_delay"), command=self.test_stamp_delay).pack(side=tk.LEFT, padx=5)
        
    def setup_control_tab(self, parent):
        """设置执行控制标签页"""
        # 创建滚动框架
        canvas = tk.Canvas(parent)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # 步骤控制区域
        steps_frame = ttk.LabelFrame(scrollable_frame, text=self.get_text("step_control"), padding="10")
        steps_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.step_vars = {}
        
        # 主要步骤
        main_steps = [
            ("read_config", "step_read_config"),
            ("start_browser", "step_start_browser"),
            ("close_popup", "step_close_popup"),
            ("enter_login", "step_enter_login"),
            ("login_account", "step_login_account"),
            ("close_login_popup", "step_close_login_popup"),
            ("process_files", "step_process_files")
        ]
        
        # 文件处理子步骤
        file_steps = [
            ("click_pembubuhan", "step_click_pembubuhan"),
            ("upload_pdf", "step_upload_pdf"),
            ("input_date", "step_input_date"),
            ("input_doc_number", "step_input_doc_number"),
            ("select_doc_type", "step_select_doc_type"),
            ("click_last_page", "step_click_last_page"),
            ("move_stamp", "step_move_stamp"),
            ("click_bubuhkan", "step_click_bubuhkan"),
            ("input_pin", "step_input_pin"),
            ("confirm_pin", "step_confirm_pin"),
            ("download_file", "step_download_file"),
            ("close_tips_popup", "step_close_tips_popup")
        ]
        
        # 创建主要步骤控制
        row = 0
        for step_key, step_text_key in main_steps:
            var = tk.BooleanVar(value=self.steps[step_key]["enabled"])
            self.step_vars[step_key] = var
            
            # 使用颜色区分主步骤
            cb = ttk.Checkbutton(steps_frame, text=self.get_text(step_text_key), variable=var)
            cb.grid(row=row, column=0, sticky=tk.W, padx=5, pady=2)
            row += 1
            
            # 如果是处理文件步骤，添加子步骤
            if step_key == "process_files":
                for sub_step_key, sub_step_text_key in file_steps:
                    sub_var = tk.BooleanVar(value=self.steps[sub_step_key]["enabled"])
                    self.step_vars[sub_step_key] = sub_var
                    
                    sub_cb = ttk.Checkbutton(steps_frame, text=self.get_text(sub_step_text_key), variable=sub_var)
                    sub_cb.grid(row=row, column=0, sticky=tk.W, padx=20, pady=1)
                    row += 1
        
        # 控制按钮
        step_button_frame = ttk.Frame(steps_frame)
        step_button_frame.grid(row=row, column=0, columnspan=2, pady=10)
        
        ttk.Button(step_button_frame, text=self.get_text("enable_all"), command=self.select_all_steps).pack(side=tk.LEFT, padx=5)
        ttk.Button(step_button_frame, text=self.get_text("disable_all"), command=self.deselect_all_steps).pack(side=tk.LEFT, padx=5)
        ttk.Button(step_button_frame, text=self.get_text("save_settings"), command=self.save_step_config).pack(side=tk.LEFT, padx=5)
        
        # 元素选择器配置区域
        selectors_frame = ttk.LabelFrame(scrollable_frame, text=self.get_text("selector_config"), padding="10")
        selectors_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.selector_vars = {}
        selector_row = 0
        
        # 分类显示选择器
        selector_groups = [
            ("website_config", ["website_url"]),
            ("popup_related", ["popup_close", "modal_close"]),
            ("login_related", ["login_button", "username_input", "password_input", "captcha_input", "captcha_canvas", "submit_login"]),
            ("file_upload", ["pembubuhan_button", "file_input", "date_input", "doc_number_input", "doc_type_dropdown", "doc_type_option", "last_button"]),
            ("stamp_operation", ["stamp_element", "bubuhkan_button", "confirm_yes_button"]),
            ("pin_download", ["pin_inputs", "continue_button", "download_button"])
        ]
        
        for group_key, selector_keys in selector_groups:
            # 分组标题
            group_label = ttk.Label(selectors_frame, text=self.get_text(group_key), font=("Arial", 9, "bold"))
            group_label.grid(row=selector_row, column=0, columnspan=3, sticky=tk.W, pady=(8, 3))
            selector_row += 1
            
            # 该分组的选择器
            for key in selector_keys:
                if key in self.selectors:
                    ttk.Label(selectors_frame, text=f"  {key}:", font=("Arial", 8)).grid(
                        row=selector_row, column=0, sticky=tk.W, padx=5, pady=1)
                    
                    var = tk.StringVar(value=self.selectors[key])
                    self.selector_vars[key] = var
                    
                    entry = ttk.Entry(selectors_frame, textvariable=var, width=50)
                    entry.grid(row=selector_row, column=1, padx=5, pady=1, sticky=tk.W+tk.E)
                    
                    selector_row += 1
        
        # 选择器控制按钮
        selector_button_frame = ttk.Frame(selectors_frame)
        selector_button_frame.grid(row=selector_row, column=0, columnspan=2, pady=10)
        
        ttk.Button(selector_button_frame, text=self.get_text("save_selector_config"), command=self.save_selector_config).pack(side=tk.LEFT, padx=5)
        ttk.Button(selector_button_frame, text=self.get_text("reset_defaults"), command=self.reset_selectors).pack(side=tk.LEFT, padx=5)
        ttk.Button(selector_button_frame, text=self.get_text("test_selectors"), command=self.test_selectors).pack(side=tk.LEFT, padx=5)
        
        # 配置选择器框架的列权重
        selectors_frame.columnconfigure(1, weight=1)
        
    def setup_log_tab(self, parent):
        self.log_text = scrolledtext.ScrolledText(parent, width=80, height=25)
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)


    # ===【步骤方法：点击 PEMBUBUHAN（稳健版）】==============================
    def _click_pembubuhan(self):
        try:
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC

            sel = self.selectors.get("pembubuhan_button", "button.my-other-step")

            # ① 清理常见挡板
            self.driver.execute_script("""
                (function(){
                const kill = [
                    '.swal-modal','.swal-overlay--show-modal',
                    '.modal.show','.overlay','.backdrop','.toast','.sticky-top',
                    'img[src*="infografis-stamping"]'
                ];
                kill.forEach(s => document.querySelectorAll(s).forEach(n => n.style.display='none'));
                })();
            """)

            # ② 滚动到按钮并点击（可点击→点击；失败→JS点击兜底）
            btn = WebDriverWait(self.driver, self.delays["file_upload"]).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, sel))
            )
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center', inline:'center'});", btn)
            try:
                WebDriverWait(self.driver, self.delays["file_upload"]).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, sel))
                ).click()
            except Exception:
                self.driver.execute_script("arguments[0].click();", btn)

            # ③ 等待盖章 UI 出现（任一即可）
            def _has_stamping_ui(d):
                return bool(d.find_elements(By.CSS_SELECTOR, ".react-pdf__Page__canvas")) \
                    or bool(d.find_elements(By.CSS_SELECTOR, "#resize-drag"))
            WebDriverWait(self.driver, 15).until(_has_stamping_ui)

            self.log_message("✅ 已进入盖章页面（检测到 Canvas / #resize-drag）")
            return True

        except Exception as e:
            self.log_message(f"❌ 点击【PEMBUBUHAN】失败：{e}")
            return False

        
    def log_message(self, message):
        try:
            # 检查窗口是否还存在
            if not self.root or not self.root.winfo_exists():
                print(f"[{datetime.now().strftime('%H:%M:%S')}] {message}")  # 回退到控制台输出
                return
                
            timestamp = datetime.now().strftime("%H:%M:%S")
            self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
            self.log_text.see(tk.END)
            self.root.update_idletasks()
        except tk.TclError:
            # 如果GUI已被销毁，回退到控制台输出
            print(f"[{datetime.now().strftime('%H:%M:%S')}] {message}")
        except Exception as e:
            # 其他异常也回退到控制台输出
            print(f"[{datetime.now().strftime('%H:%M:%S')}] {message}")
            print(f"[{datetime.now().strftime('%H:%M:%S')}] 日志记录异常: {e}")
        
    def save_config(self):
        """保存所有配置"""
        self.save_all_configs()
    
    def save_all_configs(self):
        """保存所有配置到config.properties文件"""
        try:
            config_lines = []
            
            # 基本账号配置
            config_lines.append(f"account={self.account_var.get()}")
            config_lines.append(f"password={self.password_var.get()}")
            config_lines.append(f"pin={self.pin_var.get()}")
            config_lines.append(f"stamp_x={self.stamp_x_var.get()}")
            config_lines.append(f"stamp_y={self.stamp_y_var.get()}")
            config_lines.append(f"auto_captcha={self.auto_captcha_var.get()}")
            config_lines.append(f"auto_text_detect={self.auto_text_detect_var.get()}")
            config_lines.append(f"search_text={self.search_text_var.get()}")
            config_lines.append(f"auto_red_detect={self.auto_red_detect_var.get()}")
            config_lines.append(f"red_tolerance={self.red_tolerance_var.get()}")
            config_lines.append(f"red_detection_radius={self.red_detection_radius_var.get()}")
            config_lines.append("")
            
            # 步骤配置
            config_lines.append("# 步骤控制配置")
            for step_key in self.steps:
                config_lines.append(f"step_{step_key}={self.steps[step_key]['enabled']}")
            config_lines.append("")
            
            # 选择器配置
            config_lines.append("# 元素选择器配置")
            for key, value in self.selectors.items():
                # 转义特殊字符
                escaped_value = value.replace("\n", "\\n").replace("\r", "\\r")
                config_lines.append(f"selector_{key}={escaped_value}")
            
            # 写入文件
            with open("config.properties", "w", encoding="utf-8") as f:
                f.write("\n".join(config_lines))
            
            self.log_message("✅ 所有配置已保存到config.properties")
            
        except Exception as e:
            self.log_message(f"❌ 保存配置失败: {e}")
        
    def load_config(self):
        """从config.properties加载所有配置"""
        try:
            if os.path.exists("config.properties"):
                with open("config.properties", "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if "=" in line and not line.startswith("#"):
                            k, v = line.split("=", 1)
                            key = k.strip()
                            value = v.strip()
                            
                            # 处理基本配置
                            if key in ["account", "password", "pin", "stamp_x", "stamp_y", "auto_captcha", "auto_text_detect", "search_text", "auto_red_detect", "red_tolerance", "red_detection_radius"]:
                                self.config[key] = value
                            
                            # 处理步骤配置
                            elif key.startswith("step_"):
                                step_key = key[5:]  # 移除 "step_" 前缀
                                if step_key in self.steps:
                                    self.steps[step_key]["enabled"] = value.lower() == "true"
                            
                            # 处理选择器配置
                            elif key.startswith("selector_"):
                                selector_key = key[9:]  # 移除 "selector_" 前缀
                                if selector_key in self.selectors:
                                    # 反转义特殊字符
                                    unescaped_value = value.replace("\\n", "\n").replace("\\r", "\r")
                                    self.selectors[selector_key] = unescaped_value
                            
                # 设置GUI变量
                self.account_var.set(self.config.get("account", ""))
                self.password_var.set(self.config.get("password", ""))
                self.pin_var.set(self.config.get("pin", ""))
                self.stamp_x_var.set(self.config.get("stamp_x", "400"))
                self.stamp_y_var.set(self.config.get("stamp_y", "400"))
                self.auto_captcha_var.set(self.config.get("auto_captcha", "True") == "True")
                self.auto_text_detect_var.set(self.config.get("auto_text_detect", "False") == "True")
                self.search_text_var.set(self.config.get("search_text", "meterai"))
                self.auto_red_detect_var.set(self.config.get("auto_red_detect", "False") == "True")
                self.red_tolerance_var.set(self.config.get("red_tolerance", "20"))
                self.red_detection_radius_var.set(self.config.get("red_detection_radius", "5"))
                
                self.log_message("✅ 配置文件加载成功")
            else:
                self.log_message("⚠️ 配置文件不存在，使用默认配置")
            
        except Exception as e:
            self.log_message(f"❌ 加载配置文件失败: {e}")
    
    
    def update_gui_from_config(self):
        """从配置更新GUI界面"""
        try:
            # 更新步骤选择框
            if hasattr(self, 'step_vars'):
                for step_key, var in self.step_vars.items():
                    if step_key in self.steps:
                        var.set(self.steps[step_key]["enabled"])
            
            # 更新选择器输入框
            if hasattr(self, 'selector_vars'):
                for key, var in self.selector_vars.items():
                    if key in self.selectors:
                        var.set(self.selectors[key])
            
        except Exception as e:
            self.log_message(f"⚠️ 更新GUI界面失败: {e}")
            
    def save_delay_config(self):
        """保存延时配置到当前设置"""
        try:
            # 更新延时设置
            self.log_message("🔄 开始保存延时配置...")
            
            # 显示保存前的状态
            self.log_message(f"🔍 保存前 stamp_move GUI值: {self.delay_vars['stamp_move'].get()}")
            self.log_message(f"🔍 保存前 stamp_move delays值: {self.delays['stamp_move']}")
            
            self.update_delays()
            
            # 显示保存后的状态
            self.log_message(f"🔍 保存后 stamp_move GUI值: {self.delay_vars['stamp_move'].get()}")
            self.log_message(f"🔍 保存后 stamp_move delays值: {self.delays['stamp_move']}")
            
            self.log_message("✅ 延时配置已保存")
        except Exception as e:
            self.log_message(f"❌ 保存延时配置失败: {e}")
            import traceback
            self.log_message(f"🔍 详细错误: {traceback.format_exc()}")
    
    def reset_delays(self):
        default_delays = {
            "page_load": 5,
            "popup_close": 3,
            "login_wait": 90,
            "after_login": 5,
            "file_upload": 10,
            "stamp_move": 1.0,
            "payment_confirm": 60,
            "pin_input": 0.2,
            "download_wait": 15,
            "between_files": 2
        }
        
        for key, value in default_delays.items():
            self.delay_vars[key].set(str(value))
        
        self.log_message("✅ 延时配置已重置为默认值")
    
    def test_stamp_delay(self):
        """测试印章移动延时是否正常工作"""
        try:
            self.log_message("🧪 开始测试印章移动延时...")
            
            # 首先更新延时配置
            self.update_delays()
            
            # 获取当前延时值
            delay_value = self.delays["stamp_move"]
            self.log_message(f"🔍 测试延时值: {delay_value} 秒")
            
            # 测试safe_sleep函数
            self.log_message(f"⏱️ 开始测试等待 {delay_value} 秒...")
            start_time = time.time()
            self.safe_sleep(delay_value)
            end_time = time.time()
            actual_time = end_time - start_time
            
            self.log_message(f"✅ 测试完成！预期: {delay_value}秒, 实际: {actual_time:.2f}秒")
            
            # 计算误差
            error = abs(actual_time - float(delay_value))
            error_percent = (error / float(delay_value)) * 100
            self.log_message(f"📊 误差: {error:.2f}秒 ({error_percent:.1f}%)")
            
        except Exception as e:
            self.log_message(f"❌ 测试失败: {e}")
            import traceback
            self.log_message(f"🔍 详细错误: {traceback.format_exc()}")
    
    def select_all_steps(self):
        """选择所有步骤"""
        for var in self.step_vars.values():
            var.set(True)
        self.log_message("✅ 已选择所有步骤")
    
    def deselect_all_steps(self):
        """取消选择所有步骤"""
        for var in self.step_vars.values():
            var.set(False)
        self.log_message("❌ 已取消选择所有步骤")
    
    def save_step_config(self):
        """保存步骤配置"""
        try:
            for step_key, var in self.step_vars.items():
                self.steps[step_key]["enabled"] = var.get()
            
            # 保存到文件
            self.save_all_configs()
        except Exception as e:
            self.log_message(f"❌ 保存步骤配置失败: {e}")
    
    def save_selector_config(self):
        """保存选择器配置"""
        try:
            for key, var in self.selector_vars.items():
                self.selectors[key] = var.get()
            
            # 保存到文件
            self.save_all_configs()
        except Exception as e:
            self.log_message(f"❌ 保存选择器配置失败: {e}")
    
    def reset_selectors(self):
        """重置选择器为默认值"""
        default_selectors = {
            "website_url": "https://e-meterai.co.id/",
            "popup_close": ".close",
            "login_button": ".rn-button-style--2",
            "username_input": "#user",
            "password_input": "#password",
            "captcha_input": "#user_captcha_input",
            "captcha_canvas": "#canv",
            "submit_login": "//button[@type='submit' and contains(text(), 'Log In')]",
            "modal_close": "button.close",
            "pembubuhan_button": "button.my-other-step",
            "file_input": "input[type='file']",
            "date_input": "#tgldoc",
            "doc_number_input": "input[placeholder*='nomor dokumen']",
            "doc_type_dropdown": "div.css-yk16xz-control",
            "doc_type_option": "//div[contains(text(), 'Dokumen Transaksi')]",
            "last_button": "//button[@class='btn' and normalize-space(text())='Last']",
            "stamp_element": "#resize-drag",
            "bubuhkan_button": "//button[contains(text(), 'Bubuhkan e-Meterai')]",
            "confirm_yes_button": "//button[contains(text(), 'Ya')]",
            "pin_inputs": "input.pincode-input-text",
            "continue_button": "//button[text()='Lanjutkan']",
            "download_button": "//button[contains(text(), 'UNDUH')]"
        }
        
        for key, default_value in default_selectors.items():
            if key in self.selector_vars:
                self.selector_vars[key].set(default_value)
                self.selectors[key] = default_value
        
        self.log_message("✅ 选择器配置已重置为默认值")
    
    def test_selectors(self):
        """测试选择器配置（需要在有浏览器的情况下）"""
        if not self.driver:
            self.log_message("⚠️ 请先启动自动化流程后再测试选择器")
            return
        
        self.log_message("🧪 开始测试选择器...")
        test_results = {}
        
        for key, selector in self.selectors.items():
            try:
                if selector.startswith("//"):
                    # XPath选择器
                    elements = self.driver.find_elements(By.XPATH, selector)
                elif selector.startswith("#"):
                    # ID选择器
                    elements = self.driver.find_elements(By.ID, selector[1:])
                elif selector.startswith("."):
                    # Class选择器
                    elements = self.driver.find_elements(By.CLASS_NAME, selector[1:])
                else:
                    # CSS选择器
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                
                test_results[key] = len(elements)
                status = "✅" if len(elements) > 0 else "❌"
                self.log_message(f"  {status} {key}: 找到 {len(elements)} 个元素")
                
            except Exception as e:
                test_results[key] = 0
                self.log_message(f"  ❌ {key}: 测试失败 - {e}")
        
        successful_tests = sum(1 for count in test_results.values() if count > 0)
        total_tests = len(test_results)
        self.log_message(f"🎯 测试完成: {successful_tests}/{total_tests} 个选择器可用")
    
    def is_step_enabled(self, step_key):
        """检查步骤是否启用"""
        return self.steps.get(step_key, {}).get("enabled", True)
    
    def log_step_skip(self, step_key):
        """记录跳过的步骤"""
        step_name = self.steps.get(step_key, {}).get("name", step_key)
        self.log_message(f"⏭️ 跳过步骤: {step_name}")
    
    def execute_step(self, step_key, step_function, *args, **kwargs):
        """执行步骤（如果启用）"""
        if self.is_step_enabled(step_key):
            step_name = self.steps.get(step_key, {}).get("name", step_key)
            self.log_message(f"🔄 执行步骤: {step_name}")
            return step_function(*args, **kwargs)
        else:
            self.log_step_skip(step_key)
            return True  # 跳过的步骤默认成功
            
    def update_delays(self):
        self.log_message("🔄 正在更新延时配置...")
        for key in self.delays:
            try:
                if hasattr(self, 'delay_vars') and key in self.delay_vars:
                    old_value = self.delays[key]
                    new_value = float(self.delay_vars[key].get())
                    self.delays[key] = new_value
                    if old_value != new_value:
                        self.log_message(f"  📝 {key}: {old_value} → {new_value} 秒")
            except (ValueError, AttributeError):
                self.log_message(f"⚠️ 延时配置 {key} 值无效，使用默认值: {self.delays[key]}")
        
        # 特别显示印章移动延时
        self.log_message(f"🖼️ 当前印章移动延时: {self.delays['stamp_move']} 秒")
        return True  # 返回成功标志
    
    def detect_red_points_in_pdf_file(self, pdf_path):
        """直接解析PDF文件检测红点，不依赖浏览器截图"""
        try:
            self.log_message(f"🔍 开始直接解析PDF文件中的红点: {pdf_path}")
            
            # 打开PDF文档
            doc = fitz.open(pdf_path)
            if doc.page_count == 0:
                self.log_message("❌ PDF文档为空")
                return None, None
            
            # 默认检测最后一页（通常印章在最后一页）
            page_num = doc.page_count - 1
            page = doc[page_num]
            self.log_message(f"📄 检测第 {page_num + 1} 页 (共 {doc.page_count} 页)")
            
            # 将PDF页面转换为图像
            mat = fitz.Matrix(3.0, 3.0)  # 3倍缩放提高红点检测精度
            pix = page.get_pixmap(matrix=mat)
            img_data = pix.tobytes("png")
            
            # 转换为OpenCV格式
            image = Image.open(io.BytesIO(img_data))
            cv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
            
            self.log_message(f"📐 PDF页面尺寸: {cv_image.shape[1]}x{cv_image.shape[0]} 像素")
            
            # 获取配置参数
            tolerance = int(self.red_tolerance_var.get())
            detection_radius = int(self.red_detection_radius_var.get())
            
            # 检测红色像素 (RGB纯红色)
            lower_red = np.array([0, 0, 255-tolerance])      # BGR格式
            upper_red = np.array([tolerance, tolerance, 255])
            red_mask = cv2.inRange(cv_image, lower_red, upper_red)
            
            # 高斯滤波减少噪声
            red_mask_blur = cv2.GaussianBlur(red_mask, (5, 5), 0)
            
            # 查找红色像素密度最高的点
            red_points = []
            height, width = red_mask.shape
            
            # 使用精密滑动窗口检测红点，步长减小以提高精度
            step_size = max(1, detection_radius // 2)  # 使用更小的步长
            for y in range(detection_radius, height - detection_radius, step_size):
                for x in range(detection_radius, width - detection_radius, step_size):
                    # 在当前点周围的圆形区域内统计红色像素
                    mask_region = np.zeros_like(red_mask_blur)
                    cv2.circle(mask_region, (x, y), detection_radius, 255, -1)
                    
                    # 计算该区域内的红色像素密度
                    red_pixel_count = cv2.countNonZero(cv2.bitwise_and(red_mask_blur, mask_region))
                    
                    # 增加密度阈值过滤，避免误检测
                    min_density = detection_radius * detection_radius * 0.1  # 至少10%的像素是红色
                    if red_pixel_count >= min_density:
                        # 计算该区域内红色像素的重心作为精确位置
                        moments = cv2.moments(cv2.bitwise_and(red_mask_blur, mask_region))
                        if moments["m00"] > 0:
                            precise_x = int(moments["m10"] / moments["m00"])
                            precise_y = int(moments["m01"] / moments["m00"])
                            
                            # 检查是否与已有红点重复（去重）
                            is_duplicate = False
                            for existing_point in red_points:
                                distance = ((precise_x - existing_point['x'])**2 + (precise_y - existing_point['y'])**2)**0.5
                                if distance < detection_radius:
                                    is_duplicate = True
                                    break
                            
                            if not is_duplicate:
                                red_points.append({
                                    'x': precise_x,
                                    'y': precise_y,
                                    'density': red_pixel_count,
                                    'radius': detection_radius
                                })
                                
                                self.log_message(f"发现红点: PDF坐标({precise_x}, {precise_y}), 密度:{red_pixel_count}")
            
            if red_points:
                # 选择密度最高的红点
                best_point = max(red_points, key=lambda p: p['density'])
                
                # 保存调试图像
                debug_image = cv_image.copy()
                for point in red_points:
                    cv2.circle(debug_image, (point['x'], point['y']), point['radius'], (0, 255, 0), 2)
                    cv2.circle(debug_image, (point['x'], point['y']), 2, (255, 0, 0), -1)
                
                # 标记最佳红点
                cv2.circle(debug_image, (best_point['x'], best_point['y']), best_point['radius'], (0, 0, 255), 3)
                cv2.circle(debug_image, (best_point['x'], best_point['y']), 3, (0, 0, 255), -1)
                
                cv2.imwrite("debug_pdf_red_detection.png", debug_image)
                self.log_message("💾 保存PDF红点检测调试图像: debug_pdf_red_detection.png")
                
                # 获取PDF页面实际尺寸（点坐标系，72 DPI）
                pdf_rect = page.rect
                pdf_width = pdf_rect.width
                pdf_height = pdf_rect.height
                
                self.log_message(f"📏 PDF实际尺寸: {pdf_width:.1f}x{pdf_height:.1f} 点")
                
                # 将像素坐标转换为PDF坐标系（点）
                scale_x = pdf_width / cv_image.shape[1]
                scale_y = pdf_height / cv_image.shape[0]
                
                pdf_x = best_point['x'] * scale_x
                pdf_y = best_point['y'] * scale_y
                
                self.log_message(f"🎯 最佳红点PDF坐标: ({pdf_x:.1f}, {pdf_y:.1f}) 点")
                
                doc.close()
                return pdf_x, pdf_y, pdf_width, pdf_height
            else:
                self.log_message("⚠️ 未在PDF中检测到红点")
                doc.close()
                return None, None, None, None
                
        except Exception as e:
            self.log_message(f"❌ PDF红点检测失败: {e}")
            import traceback
            self.log_message(f"🔍 详细错误: {traceback.format_exc()}")
            return None, None, None, None

    def convert_pdf_to_browser_coordinates(self, pdf_x, pdf_y, pdf_width, pdf_height):
        """将PDF坐标转换为浏览器坐标"""
        try:
            self.log_message("🔄 开始PDF坐标到浏览器坐标转换...")
            
            # 获取PDF canvas元素信息
            canvas_element = self.driver.find_element(By.CSS_SELECTOR, ".react-pdf__Page__canvas")
            canvas_rect = self.driver.execute_script("return arguments[0].getBoundingClientRect();", canvas_element)
            
            # 获取canvas实际显示尺寸
            canvas_width = canvas_rect['width']
            canvas_height = canvas_rect['height']
            canvas_x = canvas_rect['left']
            canvas_y = canvas_rect['top']
            
            self.log_message(f"🖼️ Canvas显示尺寸: {canvas_width:.1f}x{canvas_height:.1f}")
            self.log_message(f"📍 Canvas浏览器位置: ({canvas_x:.1f}, {canvas_y:.1f})")
            self.log_message(f"📄 PDF原始尺寸: {pdf_width:.1f}x{pdf_height:.1f} 点")
            
            # 计算缩放比例
            scale_x = canvas_width / pdf_width
            scale_y = canvas_height / pdf_height
            
            self.log_message(f"📐 坐标缩放比例: X={scale_x:.3f}, Y={scale_y:.3f}")
            
            # 转换PDF坐标到Canvas相对坐标
            canvas_rel_x = pdf_x * scale_x
            canvas_rel_y = pdf_y * scale_y
            
            # 转换为浏览器绝对坐标
            browser_x = canvas_x + canvas_rel_x
            browser_y = canvas_y + canvas_rel_y
            
            self.log_message(f"🎯 坐标转换结果:")
            self.log_message(f"  📍 PDF坐标: ({pdf_x:.1f}, {pdf_y:.1f})")
            self.log_message(f"  🖼️ Canvas相对: ({canvas_rel_x:.1f}, {canvas_rel_y:.1f})")
            self.log_message(f"  🌐 浏览器绝对: ({browser_x:.1f}, {browser_y:.1f})")
            
            return browser_x, browser_y
            
        except Exception as e:
            self.log_message(f"❌ 坐标转换失败: {e}")
            import traceback
            self.log_message(f"🔍 详细错误: {traceback.format_exc()}")
            return None, None

    def detect_red_points_in_canvas(self):
        """从Canvas元素中获取PDF内容并检测红点相对位置"""
        try:
            self.log_message("🔍 开始从Canvas检测PDF中的红点...")
            
            # 定位PDF canvas元素
            canvas_element = self.driver.find_element(By.CSS_SELECTOR, ".react-pdf__Page__canvas")
            canvas_rect = self.driver.execute_script("return arguments[0].getBoundingClientRect();", canvas_element)
            
            self.log_message(f"🎨 Canvas信息:")
            self.log_message(f"  📍 浏览器位置: ({canvas_rect['left']:.1f}, {canvas_rect['top']:.1f})")
            self.log_message(f"  📏 显示尺寸: {canvas_rect['width']:.1f}x{canvas_rect['height']:.1f}px")
            
            # 使用JavaScript获取Canvas的完整图像数据
            canvas_data = self.driver.execute_script("""
                const canvas = arguments[0];
                const context = canvas.getContext('2d');
                
                // 获取canvas的完整图像数据
                const imageData = context.getImageData(0, 0, canvas.width, canvas.height);
                
                // 创建一个临时canvas来导出图像
                const tempCanvas = document.createElement('canvas');
                tempCanvas.width = canvas.width;
                tempCanvas.height = canvas.height;
                const tempContext = tempCanvas.getContext('2d');
                tempContext.putImageData(imageData, 0, 0);
                
                // 返回base64编码的图像数据和Canvas实际尺寸
                return {
                    dataURL: tempCanvas.toDataURL('image/png'),
                    canvasWidth: canvas.width,
                    canvasHeight: canvas.height,
                    displayWidth: canvas.style.width ? parseFloat(canvas.style.width) : canvas.width,
                    displayHeight: canvas.style.height ? parseFloat(canvas.style.height) : canvas.height
                };
            """, canvas_element)
            
            if not canvas_data:
                self.log_message("❌ 无法获取Canvas图像数据")
                return None, None
            
            self.log_message(f"📐 Canvas实际尺寸: {canvas_data['canvasWidth']}x{canvas_data['canvasHeight']} 像素")
            self.log_message(f"🖼️ Canvas显示尺寸: {canvas_data['displayWidth']:.1f}x{canvas_data['displayHeight']:.1f}px")
            
            # 解码base64图像数据
            import base64
            image_data = canvas_data['dataURL'].split(',')[1]
            image_bytes = base64.b64decode(image_data)
            canvas_image = Image.open(io.BytesIO(image_bytes))
            
            # 转换为OpenCV格式
            cv_image = cv2.cvtColor(np.array(canvas_image), cv2.COLOR_RGB2BGR)
            
            # 获取配置参数
            tolerance = int(self.red_tolerance_var.get())
            detection_radius = int(self.red_detection_radius_var.get())
            
            self.log_message(f"🔍 检测参数: 容差={tolerance}, 检测半径={detection_radius}")
            
            # 检测红色像素 (RGB纯红色)
            lower_red = np.array([0, 0, 255-tolerance])      # BGR格式
            upper_red = np.array([tolerance, tolerance, 255])
            red_mask = cv2.inRange(cv_image, lower_red, upper_red)
            
            # 高斯滤波减少噪声
            red_mask_blur = cv2.GaussianBlur(red_mask, (5, 5), 0)
            
            # 查找红色像素密度最高的点
            red_points = []
            height, width = red_mask.shape
            
            # 使用精密滑动窗口检测红点，步长减小以提高精度
            step_size = max(1, detection_radius // 2)  # 使用更小的步长
            for y in range(detection_radius, height - detection_radius, step_size):
                for x in range(detection_radius, width - detection_radius, step_size):
                    # 在当前点周围的圆形区域内统计红色像素
                    mask_region = np.zeros_like(red_mask_blur)
                    cv2.circle(mask_region, (x, y), detection_radius, 255, -1)
                    
                    # 计算该区域内的红色像素密度
                    red_pixel_count = cv2.countNonZero(cv2.bitwise_and(red_mask_blur, mask_region))
                    
                    # 增加密度阈值过滤，避免误检测
                    min_density = detection_radius * detection_radius * 0.1  # 至少10%的像素是红色
                    if red_pixel_count >= min_density:
                        # 计算该区域内红色像素的重心作为精确位置
                        moments = cv2.moments(cv2.bitwise_and(red_mask_blur, mask_region))
                        if moments["m00"] > 0:
                            precise_x = int(moments["m10"] / moments["m00"])
                            precise_y = int(moments["m01"] / moments["m00"])
                            
                            # 检查是否与已有红点重复（去重）
                            is_duplicate = False
                            for existing_point in red_points:
                                distance = ((precise_x - existing_point['canvas_x'])**2 + (precise_y - existing_point['canvas_y'])**2)**0.5
                                if distance < detection_radius:
                                    is_duplicate = True
                                    break
                            
                            if not is_duplicate:
                                red_points.append({
                                    'canvas_x': precise_x,  # Canvas像素坐标
                                    'canvas_y': precise_y,  # Canvas像素坐标
                                    'density': red_pixel_count,
                                    'radius': detection_radius
                                })
                                
                                self.log_message(f"发现红点: Canvas像素坐标({precise_x}, {precise_y}), 密度:{red_pixel_count}")
            
            if red_points:
                # 选择密度最高的红点
                best_point = max(red_points, key=lambda p: p['density'])
                
                # 保存调试图像
                debug_image = cv_image.copy()
                for point in red_points:
                    cv2.circle(debug_image, (point['canvas_x'], point['canvas_y']), point['radius'], (0, 255, 0), 2)
                    cv2.circle(debug_image, (point['canvas_x'], point['canvas_y']), 2, (255, 0, 0), -1)
                
                # 标记最佳红点
                cv2.circle(debug_image, (best_point['canvas_x'], best_point['canvas_y']), best_point['radius'], (0, 0, 255), 3)
                cv2.circle(debug_image, (best_point['canvas_x'], best_point['canvas_y']), 3, (0, 0, 255), -1)
                
                cv2.imwrite("debug_canvas_red_detection.png", debug_image)
                self.log_message("💾 保存Canvas红点检测调试图像: debug_canvas_red_detection.png")
                
                # 直接返回Canvas像素坐标，用于印章定位
                canvas_pixel_x = best_point['canvas_x']
                canvas_pixel_y = best_point['canvas_y']
                
                # 计算缩放比例（Canvas实际尺寸 vs 显示尺寸）
                scale_x = canvas_data['displayWidth'] / canvas_data['canvasWidth']
                scale_y = canvas_data['displayHeight'] / canvas_data['canvasHeight']
                
                # 计算在Canvas显示区域中的相对坐标（这才是我们要用的）
                canvas_display_x = canvas_pixel_x * scale_x
                canvas_display_y = canvas_pixel_y * scale_y
                
                self.log_message(f"🎯 详细Canvas坐标分析:")
                self.log_message(f"  🖼️ Canvas像素坐标: ({canvas_pixel_x}, {canvas_pixel_y})")
                self.log_message(f"  📏 Canvas实际尺寸: {canvas_data['canvasWidth']}x{canvas_data['canvasHeight']} 像素")
                self.log_message(f"  🖥️ Canvas显示尺寸: {canvas_data['displayWidth']:.1f}x{canvas_data['displayHeight']:.1f} px")
                self.log_message(f"  📐 缩放比例: X={scale_x:.3f}, Y={scale_y:.3f}")
                self.log_message(f"  📋 Canvas显示坐标: ({canvas_display_x:.1f}, {canvas_display_y:.1f})")
                self.log_message(f"  🌐 Canvas在浏览器位置: ({canvas_rect['left']:.1f}, {canvas_rect['top']:.1f})")
                
                # 计算红点在浏览器中的绝对位置（用于验证）
                browser_abs_x = canvas_rect['left'] + canvas_display_x
                browser_abs_y = canvas_rect['top'] + canvas_display_y
                self.log_message(f"  🎯 红点浏览器绝对位置: ({browser_abs_x:.1f}, {browser_abs_y:.1f})")
                
                # 返回Canvas显示坐标，用于直接在Canvas内定位印章
                return canvas_display_x, canvas_display_y, canvas_rect
            else:
                self.log_message("⚠️ 未在Canvas中检测到红点")
                return None, None, None
                
        except Exception as e:
            self.log_message(f"❌ Canvas红点检测失败: {e}")
            import traceback
            self.log_message(f"🔍 详细错误: {traceback.format_exc()}")
            return None, None, None
        # ===【Canvas 红色长方形识别｜返回Canvas内部像素坐标】==============================
    def detect_red_rectangle_in_canvas(self, canvas_selector: str = ".react-pdf__Page__canvas"):
        """
        从 PDF Canvas 截图，识别“红色长方形”（发票底部红条），返回：
            (cx, cy, bbox, cw, ch)
            cx, cy ：红块中心（Canvas 内部像素坐标）
            bbox   ：(x, y, w, h)  红块外接矩形（Canvas 内部像素）
            cw, ch ：Canvas 内部像素尺寸
        识别失败返回 (None, None, None, cw, ch)
        """
        try:
            # ---【段落一：抓取Canvas像素与尺寸】---
            info = self.driver.execute_script("""
                const cvs = document.querySelector(arguments[0]);
                if (!cvs) return null;
                return { dataUrl: cvs.toDataURL('image/png'), cw: cvs.width, ch: cvs.height };
            """, canvas_selector)
            if not info:
                self.log_message("❌ 未找到 Canvas 元素")
                return None, None, None, 0, 0

            b64 = info["dataUrl"].split(",")[-1]
            img = np.asarray(Image.open(io.BytesIO(base64.b64decode(b64))).convert("RGB"))
            img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

            # ---【段落二：颜色阈值与形态学清理】---
            hsv  = cv2.cvtColor(cv2.GaussianBlur(img, (3,3), 0), cv2.COLOR_BGR2HSV)
            # 红色两段（可按实际微调 S/V）
            m1 = cv2.inRange(hsv, np.array([  0,  90,  80], np.uint8), np.array([ 10,255,255], np.uint8))
            m2 = cv2.inRange(hsv, np.array([170,  90,  80], np.uint8), np.array([180,255,255], np.uint8))
            mask = cv2.morphologyEx(m1 | m2, cv2.MORPH_OPEN,  np.ones((5,5),np.uint8), iterations=1)
            mask = cv2.morphologyEx(mask,     cv2.MORPH_CLOSE, np.ones((5,5),np.uint8), iterations=2)

            # ---【段落三：轮廓筛选（偏好大面积、横向、靠下）】---
            cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            H, W = mask.shape[:2]
            area_min = max(200, int(0.0008 * W * H))
            best, best_score = None, -1.0

            for c in cnts:
                x, y, w, h = cv2.boundingRect(c)
                area = w * h
                if area < area_min:
                    continue
                aspect     = w / float(h + 1e-6)                     # 横向优先
                rect_ratio = cv2.contourArea(c) / float(area+1e-6)   # 接近矩形优先
                score = (min(aspect, 10.0) * 0.6) + (rect_ratio * 0.3) + (min(area/(W*H), 0.05) * 0.1)
                if y > H * 0.5:  # 偏好在下半区域
                    score += 0.2
                if score > best_score:
                    best_score, best = score, (x, y, w, h)

            if not best:
                self.log_message("⚠️ 未检测到红色长方形（将返回None）")
                # 可输出调试图：cv2.imwrite("debug_canvas_red_rect_none.png", cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR))
                return None, None, None, int(info["cw"]), int(info["ch"])

            x, y, w, h = best
            cx = x + w / 2.0
            cy = y + h / 2.0

            # ---【段落四：调试可视化（可选）】---
            try:
                dbg = img.copy()
                cv2.rectangle(dbg, (x, y), (x+w, y+h), (0,255,255), 2)
                cv2.circle(dbg, (int(cx), int(cy)), 6, (0,255,0), -1)
                cv2.imwrite("debug_canvas_red_rect.png", dbg)
            except Exception:
                pass

            self.log_message(f"✅ 红块 bbox={best}, center(Canvas像素)=({cx:.1f},{cy:.1f})")
            return float(cx), float(cy), best, int(info["cw"]), int(info["ch"])

        except Exception as e:
            self.log_message(f"❌ detect_red_rectangle_in_canvas 出错: {e}")
            self.log_message(f"🔍 详细错误: {traceback.format_exc()}")
            return None, None, None, 0, 0
        

    def detect_red_points_in_pdf(self):
        """检测PDF中的红点并返回最佳位置"""
        try:
            self.log_message("🔍 开始检测PDF中的红点...")
            
            # 首先尝试从Canvas获取完整内容
            browser_x, browser_y, canvas_rect = self.detect_red_points_in_canvas()
            if browser_x is not None and browser_y is not None:
                return browser_x, browser_y
            
            # 如果Canvas检测失败，尝试页面截图方式（保留作为备选）
            self.log_message("🔄 Canvas检测失败，尝试页面截图方式...")
            
            # 首先定位PDF canvas元素
            try:
                canvas_element = self.driver.find_element(By.CSS_SELECTOR, ".react-pdf__Page__canvas")
                canvas_location = canvas_element.location
                canvas_size = canvas_element.size
                self.log_message(f"🎨 找到PDF canvas: 位置({canvas_location['x']}, {canvas_location['y']}) 尺寸({canvas_size['width']}x{canvas_size['height']})")
            except Exception as e:
                self.log_message(f"⚠️ 未找到PDF canvas元素: {e}")
                canvas_location = {'x': 0, 'y': 0}
                canvas_size = {'width': 0, 'height': 0}
            
            # 获取当前页面截图
            screenshot = self.driver.get_screenshot_as_png()
            screenshot_image = Image.open(io.BytesIO(screenshot))
            cv_image = cv2.cvtColor(np.array(screenshot_image), cv2.COLOR_RGB2BGR)
            
            # 获取canvas区域信息用于后续过滤
            canvas_x1, canvas_y1, canvas_x2, canvas_y2 = 0, 0, cv_image.shape[1], cv_image.shape[0]
            if canvas_size['width'] > 0 and canvas_size['height'] > 0:
                canvas_x1 = canvas_location['x']
                canvas_y1 = canvas_location['y']
                canvas_x2 = canvas_x1 + canvas_size['width']
                canvas_y2 = canvas_y1 + canvas_size['height']
                
                self.log_message(f"📍 PDF canvas区域: ({canvas_x1},{canvas_y1}) 到 ({canvas_x2},{canvas_y2})")
            else:
                self.log_message("⚠️ 未找到canvas区域，将在整个页面检测")
            
            # 获取配置参数
            tolerance = int(self.red_tolerance_var.get())
            detection_radius = int(self.red_detection_radius_var.get())
            
            # 检测红色像素 (RGB纯红色)
            lower_red = np.array([0, 0, 255-tolerance])      # BGR格式
            upper_red = np.array([tolerance, tolerance, 255])
            red_mask = cv2.inRange(cv_image, lower_red, upper_red)
            
            self.log_message(f"🔍 检测红点，容差: ±{tolerance}, 检测半径: {detection_radius}")
            
            # 备选方法：如果直接RGB检测效果不好，使用HSV检测
            if cv2.countNonZero(red_mask) < 50:  # 降低阈值，因为红点可能很小
                self.log_message("🔄 RGB检测结果不足，尝试HSV红点检测...")
                
                hsv = cv2.cvtColor(cv_image, cv2.COLOR_BGR2HSV)
                
                # HSV红色范围
                lower_red1 = np.array([0, 150, 150])    # 降低饱和度和亮度要求
                upper_red1 = np.array([10, 255, 255])
                lower_red2 = np.array([170, 150, 150])
                upper_red2 = np.array([180, 255, 255])
                
                mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
                mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
                red_mask = mask1 + mask2
                
                self.log_message("🎯 使用HSV红点检测")
            
            # 高斯滤波减少噪声
            red_mask_blur = cv2.GaussianBlur(red_mask, (5, 5), 0)
            
            # 查找红色像素密度最高的点
            red_points = []
            height, width = red_mask.shape
            
            # 使用精密滑动窗口检测红点，步长减小以提高精度
            step_size = max(1, detection_radius // 2)  # 使用更小的步长
            for y in range(detection_radius, height - detection_radius, step_size):
                for x in range(detection_radius, width - detection_radius, step_size):
                    # 检查是否在canvas区域内
                    if not (x >= canvas_x1 and x <= canvas_x2 and y >= canvas_y1 and y <= canvas_y2):
                        continue
                    
                    # 在当前点周围的圆形区域内统计红色像素
                    mask_region = np.zeros_like(red_mask_blur)
                    cv2.circle(mask_region, (x, y), detection_radius, 255, -1)
                    
                    # 计算该区域内的红色像素密度
                    red_pixel_count = cv2.countNonZero(cv2.bitwise_and(red_mask_blur, mask_region))
                    
                    # 增加密度阈值过滤，避免误检测
                    min_density = detection_radius * detection_radius * 0.1  # 至少10%的像素是红色
                    if red_pixel_count >= min_density:
                        # 计算该区域内红色像素的重心作为精确位置
                        moments = cv2.moments(cv2.bitwise_and(red_mask_blur, mask_region))
                        if moments["m00"] > 0:
                            precise_x = int(moments["m10"] / moments["m00"])
                            precise_y = int(moments["m01"] / moments["m00"])
                            
                            # 检查是否与已有红点重复（去重）
                            is_duplicate = False
                            for existing_point in red_points:
                                distance = ((precise_x - existing_point['x'])**2 + (precise_y - existing_point['y'])**2)**0.5
                                if distance < detection_radius:
                                    is_duplicate = True
                                    break
                            
                            if not is_duplicate:
                                red_points.append({
                                    'x': precise_x,
                                    'y': precise_y,
                                    'density': red_pixel_count,
                                    'radius': detection_radius
                                })
                                
                                self.log_message(f"发现红点: 浏览器坐标({precise_x}, {precise_y}), 密度:{red_pixel_count}")
            
            if red_points:
                # 选择密度最高的红点
                best_point = max(red_points, key=lambda p: p['density'])
                self.log_message(f"🎯 选择最佳红点: 浏览器坐标({best_point['x']}, {best_point['y']})")
                
                # 保存检测结果图像用于调试
                debug_image = cv_image.copy()
                for point in red_points:
                    cv2.circle(debug_image, (point['x'], point['y']), point['radius'], (0, 255, 0), 2)
                    cv2.circle(debug_image, (point['x'], point['y']), 2, (255, 0, 0), -1)
                
                # 标记最佳红点
                cv2.circle(debug_image, (best_point['x'], best_point['y']), best_point['radius'], (0, 0, 255), 3)
                cv2.circle(debug_image, (best_point['x'], best_point['y']), 3, (0, 0, 255), -1)
                
                # 保存调试图像
                cv2.imwrite("debug_red_detection.png", debug_image)
                self.log_message("💾 保存红点检测调试图像: debug_red_detection.png")
                
                return best_point['x'], best_point['y']
            else:
                self.log_message("⚠️ 未检测到红点")
                return None, None
                
        except Exception as e:
            self.log_message(f"❌ 红点检测失败: {e}")
            import traceback
            self.log_message(f"🔍 详细错误: {traceback.format_exc()}")
            return None, None
    
    def convert_canvas_to_browser_coords(self, canvas_x, canvas_y):
        """将Canvas像素坐标转换为浏览器绝对坐标"""
        try:
            js_code = """
                const canvas = document.querySelector(".react-pdf__Page__canvas");
                if (canvas) {{
                    const canvasRect = canvas.getBoundingClientRect();
                    const scaleX = canvasRect.width / canvas.width;
                    const scaleY = canvasRect.height / canvas.height;
                    
                    const displayX = {canvas_x} * scaleX;
                    const displayY = {canvas_y} * scaleY;
                    
                    const browserX = canvasRect.left + displayX;
                    const browserY = canvasRect.top + displayY;
                    
                    return {{
                        browserX: browserX,
                        browserY: browserY,
                        canvasRect: canvasRect,
                        scale: {{scaleX: scaleX, scaleY: scaleY}}
                    }};
                }} else {{
                    return {{error: "Canvas not found"}};
                }}
            """
            
            result = self.driver.execute_script(js_code.format(
                canvas_x=canvas_x,
                canvas_y=canvas_y
            ))
            
            if result and 'error' not in result:
                self.log_message(f"Canvas坐标({canvas_x}, {canvas_y}) -> 浏览器坐标({result['browserX']:.1f}, {result['browserY']:.1f})")
                return result['browserX'], result['browserY']
            else:
                self.log_message("Canvas坐标转换失败，使用原坐标")
                return canvas_x, canvas_y
                
        except Exception as e:
            self.log_message(f"坐标转换出错: {e}")
            return canvas_x, canvas_y
    
    def detect_text_in_pdf(self, search_text="meterai"):
        """使用OCR检测PDF中的特定文字并返回位置"""
        try:
            self.log_message(f"🔍 开始检测PDF中的文字: '{search_text}'")
            
            # 首先定位PDF canvas元素
            try:
                canvas_element = self.driver.find_element(By.CSS_SELECTOR, ".react-pdf__Page__canvas")
                canvas_location = canvas_element.location
                canvas_size = canvas_element.size
                self.log_message(f"🎨 找到PDF canvas: 位置({canvas_location['x']}, {canvas_location['y']}) 尺寸({canvas_size['width']}x{canvas_size['height']})")
            except Exception as e:
                self.log_message(f"⚠️ 未找到PDF canvas元素: {e}")
                # 如果找不到canvas，回退到原来的方法
                canvas_location = {'x': 0, 'y': 0}
                canvas_size = {'width': 0, 'height': 0}
            
            # 获取当前页面截图
            screenshot = self.driver.get_screenshot_as_png()
            screenshot_image = Image.open(io.BytesIO(screenshot))
            
            # 保存调试截图
            screenshot_image.save("debug_text_detection_full.png")
            self.log_message("💾 保存完整页面截图: debug_text_detection_full.png")
            
            # 转换为numpy数组供easyOCR使用
            image_array = np.array(screenshot_image)
            
            # 获取canvas区域信息用于后续过滤
            canvas_x1, canvas_y1, canvas_x2, canvas_y2 = 0, 0, image_array.shape[1], image_array.shape[0]
            if canvas_size['width'] > 0 and canvas_size['height'] > 0:
                canvas_x1 = canvas_location['x']
                canvas_y1 = canvas_location['y']
                canvas_x2 = canvas_x1 + canvas_size['width']
                canvas_y2 = canvas_y1 + canvas_size['height']
                
                self.log_message(f"📍 PDF canvas区域: ({canvas_x1},{canvas_y1}) 到 ({canvas_x2},{canvas_y2})")
            else:
                self.log_message("⚠️ 未找到canvas区域，将在整个页面检测")
            
            # 初始化easyOCR（支持中英文，以防文档包含中文）
            reader = easyocr.Reader(['en', 'id'], gpu=False, verbose=False)  # 支持英语和印尼语
            self.log_message("✅ OCR引擎初始化完成")
            
            # 进行OCR识别，获取详细信息
            results = reader.readtext(
                image_array,
                detail=1,  # 返回详细信息包括位置
                paragraph=False,
                width_ths=0.7,
                height_ths=0.7
            )
            
            self.log_message(f"📊 OCR识别到 {len(results)} 个文本区域")
            
            # 搜索目标文字
            target_positions = []
            search_text_lower = search_text.lower()
            
            for (bbox, text, confidence) in results:
                detected_text = text.lower().strip()
                
                # 记录所有检测到的文字（用于调试）
                self.log_message(f"📝 检测到文字: '{text}' (置信度: {confidence:.2f})")
                
                # 检查是否包含目标文字
                if search_text_lower in detected_text:
                    # 计算边界框的中心点
                    bbox_array = np.array(bbox)
                    center_x = int(np.mean(bbox_array[:, 0]))
                    center_y = int(np.mean(bbox_array[:, 1]))
                    
                    # 检查文字中心是否在canvas区域内
                    is_in_canvas = (
                        center_x >= canvas_x1 and center_x <= canvas_x2 and
                        center_y >= canvas_y1 and center_y <= canvas_y2
                    )
                    
                    if is_in_canvas:
                        # 使用浏览器页面的绝对坐标
                        target_positions.append({
                            'x': center_x,  # 浏览器页面绝对坐标
                            'y': center_y,  # 浏览器页面绝对坐标
                            'text': text,
                            'confidence': confidence,
                            'bbox': bbox
                        })
                        
                        self.log_message(f"🎯 找到目标文字: '{text}' 浏览器坐标({center_x}, {center_y}) 置信度:{confidence:.2f}")
                    else:
                        self.log_message(f"⚠️ 跳过canvas外文字: '{text}' 浏览器坐标({center_x}, {center_y})")
            
            if target_positions:
                # 选择置信度最高的匹配
                best_match = max(target_positions, key=lambda x: x['confidence'])
                self.log_message(f"✅ 选择最佳匹配: '{best_match['text']}' 浏览器坐标({best_match['x']}, {best_match['y']})")
                
                # 绘制调试图像
                debug_image = cv2.cvtColor(image_array, cv2.COLOR_RGB2BGR)
                
                # 绘制所有检测到的文字框
                for (bbox, text, confidence) in results:
                    bbox_int = np.array(bbox, dtype=np.int32)
                    cv2.polylines(debug_image, [bbox_int], True, (0, 255, 0), 2)
                
                # 高亮目标文字
                for pos in target_positions:
                    bbox_int = np.array(pos['bbox'], dtype=np.int32)
                    cv2.polylines(debug_image, [bbox_int], True, (0, 0, 255), 3)
                    # 使用浏览器页面坐标绘制中心点
                    cv2.circle(debug_image, (pos['x'], pos['y']), 10, (255, 0, 0), -1)
                
                # 保存调试图像
                cv2.imwrite("debug_text_detection.png", debug_image)
                self.log_message("💾 保存文字检测调试图像: debug_text_detection.png")
                
                return best_match['x'], best_match['y']
            else:
                self.log_message(f"⚠️ 未找到包含'{search_text}'的文字")
                return None, None
                
        except Exception as e:
            self.log_message(f"❌ 文字识别失败: {e}")
            import traceback
            self.log_message(f"🔍 详细错误: {traceback.format_exc()}")
            return None, None
    
    def test_text_detection(self):
        """测试文字识别功能"""
        if not self.driver:
            self.log_message("⚠️ 请先启动自动化流程后再测试文字识别")
            return
        
        search_text = self.search_text_var.get()
        self.log_message(f"🧪 开始测试文字识别功能，搜索: '{search_text}'")
        
        try:
            text_x, text_y = self.detect_text_in_pdf(search_text)
            if text_x is not None and text_y is not None:
                self.log_message(f"✅ 文字识别测试成功！找到'{search_text}'位置: ({text_x}, {text_y})")
                
                # 询问是否应用坐标
                response = messagebox.askyesno(self.get_text("text_detect_result"), 
                    f"{self.get_text('text_found_msg')}'{search_text}' {self.get_text('coordinates_msg')}: ({text_x}, {text_y})\n{self.get_text('auto_click_msg')}")
                if response:
                    self.stamp_x_var.set(str(text_x))
                    self.stamp_y_var.set(str(text_y))
                    self.log_message("✅ 已将检测到的坐标应用到印章位置")
            else:
                self.log_message(f"❌ 文字识别测试失败，未找到'{search_text}'")
                messagebox.showwarning(self.get_text("text_detect_result"), 
                    f"{self.get_text('text_not_found_msg')}'{search_text}'\n{self.get_text('check_text_msg')}")
        except Exception as e:
            self.log_message(f"❌ 文字识别测试出错: {e}")
            messagebox.showerror(self.get_text("test_error"), f"{self.get_text('text_detect_error_msg')}：{e}")
    
    def test_red_detection(self):
        """测试红点检测功能"""
        if not self.driver:
            self.log_message("⚠️ 请先启动自动化流程后再测试红点检测")
            return
        
        self.log_message("🧪 开始测试红点检测功能...")
        try:
            red_x, red_y = self.detect_red_points_in_pdf()
            if red_x is not None and red_y is not None:
                self.log_message(f"✅ 红点检测测试成功！检测到位置: ({red_x}, {red_y})")
                
                # 可选：更新坐标到GUI（不保存）
                response = messagebox.askyesno(self.get_text("red_detect_result"), 
                    f"{self.get_text('red_dot_found_msg')} {self.get_text('coordinates_msg')}: ({red_x}, {red_y})\n{self.get_text('auto_click_msg')}")
                if response:
                    self.stamp_x_var.set(str(red_x))
                    self.stamp_y_var.set(str(red_y))
                    self.log_message("✅ 已将检测到的坐标应用到印章位置")
            else:
                self.log_message("❌ 红点检测测试失败，未检测到红点")
                messagebox.showwarning(self.get_text("red_detect_result"), self.get_text("red_not_found_msg"))
        except Exception as e:
            self.log_message(f"❌ 红点检测测试出错: {e}")
            messagebox.showerror(self.get_text("test_error"), f"{self.get_text('red_detect_error_msg')}：{e}")
    
    def test_pdf_red_detection(self):
        """测试PDF文件红点检测功能"""
        if not self.is_window_active():
            return
        
        self.log_message("🧪 开始测试PDF文件红点检测功能...")
        try:
            # 选择PDF文件
            pdf_path = filedialog.askopenfilename(
                title="选择要测试的PDF文件",
                filetypes=[("PDF files", "*.pdf")]
            )
            
            if not pdf_path:
                self.log_message("❌ 未选择PDF文件")
                return
                
            self.log_message(f"📄 测试文件: {os.path.basename(pdf_path)}")
            
            # 执行PDF红点检测
            pdf_x, pdf_y, pdf_width, pdf_height = self.detect_red_points_in_pdf_file(pdf_path)
            
            if pdf_x is not None and pdf_y is not None:
                self.log_message(f"✅ PDF红点检测测试成功！")
                self.log_message(f"📍 PDF坐标: ({pdf_x:.1f}, {pdf_y:.1f})")
                self.log_message(f"📏 PDF尺寸: {pdf_width:.1f} x {pdf_height:.1f} 点")
                
                # 询问是否应用到配置
                response = messagebox.askyesno(self.get_text("pdf_red_detect_result"), 
                    f"{self.get_text('pdf_red_found_msg')}:\nPDF {self.get_text('coordinates_msg')}: ({pdf_x:.1f}, {pdf_y:.1f})\n\n"
                    f"注意：这是PDF原始坐标，实际使用时会自动转换为浏览器坐标。\n"
                    f"是否保存此结果以供参考？")
                
                if response:
                    # 保存检测结果到日志文件以供参考
                    with open("pdf_detection_result.txt", "w", encoding="utf-8") as f:
                        f.write(f"PDF文件: {pdf_path}\n")
                        f.write(f"检测时间: {datetime.now()}\n")
                        f.write(f"PDF坐标: ({pdf_x:.1f}, {pdf_y:.1f})\n")
                        f.write(f"PDF尺寸: {pdf_width:.1f} x {pdf_height:.1f} 点\n")
                    self.log_message("✅ 检测结果已保存到 pdf_detection_result.txt")
            else:
                self.log_message("⚠️ 未在PDF中检测到红点")
                messagebox.showwarning(self.get_text("detect_result"), self.get_text("pdf_red_not_found_msg"))
                
        except Exception as e:
            self.log_message(f"❌ PDF红点检测测试失败: {e}")
            import traceback
            self.log_message(f"🔍 详细错误: {traceback.format_exc()}")
    
    def test_canvas_red_detection(self):
        """测试Canvas红点检测功能"""
        if not self.driver:
            self.log_message("⚠️ 请先启动自动化流程并上传PDF后再测试Canvas红点检测")
            return
        
        self.log_message("🧪 开始测试Canvas红点检测功能...")
        try:
            red_x, red_y, canvas_rect = self.detect_red_points_in_canvas()
            if red_x is not None and red_y is not None:
                self.log_message(f"✅ Canvas红点检测测试成功！")
                self.log_message(f"📍 检测到红点位置: ({red_x:.1f}, {red_y:.1f})")
                
                # 询问是否应用到印章坐标
                response = messagebox.askyesno(self.get_text("canvas_red_detect_result"), 
                    f"{self.get_text('canvas_red_found_msg')}:\n{self.get_text('coordinates_msg')}: ({red_x:.1f}, {red_y:.1f})\n\n"
                    f"{self.get_text('auto_click_msg')}")
                
                if response:
                    self.stamp_x_var.set(str(int(red_x)))
                    self.stamp_y_var.set(str(int(red_y)))
                    self.log_message("✅ 已将检测到的坐标应用到印章位置")
            else:
                self.log_message("⚠️ 未在Canvas中检测到红点")
                messagebox.showwarning(self.get_text("detect_result"), self.get_text("canvas_red_not_found_msg"))
                
        except Exception as e:
            self.log_message(f"❌ Canvas红点检测测试失败: {e}")
            import traceback
            self.log_message(f"🔍 详细错误: {traceback.format_exc()}")
            messagebox.showerror(self.get_text("test_error"), f"{self.get_text('canvas_red_error_msg')}：{e}")
                
    def recognize_captcha_canvas(self):
        try:
            self.log_message("🔍 开始识别canvas验证码...")
            # 初始化easyOCR，专门配置英语识别
            reader = easyocr.Reader(
                lang_list=['en'],  # 仅使用英语模型
                gpu=False,         # 不使用GPU，提高稳定性
                verbose=False,     # 不显示详细日志
                model_storage_directory=None,  # 使用默认模型存储
                download_enabled=True  # 如果需要会自动下载模型
            )
            self.log_message("✅ easyOCR初始化完成 (英语模型)")
            
            # 查找canvas验证码元素
            canvas_element = self.driver.find_element(By.ID, "canv")
            self.log_message("✅ 找到canvas验证码元素")
            
            # 获取canvas的实际尺寸
            canvas_width = self.driver.execute_script("return arguments[0].width;", canvas_element)
            canvas_height = self.driver.execute_script("return arguments[0].height;", canvas_element)
            self.log_message(f"✅ Canvas实际尺寸: {canvas_width}x{canvas_height}")
            
            # 检查canvas是否有内容
            has_content = self.driver.execute_script("""
                var canvas = arguments[0];
                var ctx = canvas.getContext('2d');
                var imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
                var data = imageData.data;
                // 检查是否有非白色像素
                for (var i = 0; i < data.length; i += 4) {
                    if (data[i] !== 255 || data[i+1] !== 255 || data[i+2] !== 255) {
                        return true;
                    }
                }
                return false;
            """, canvas_element)
            self.log_message(f"✅ Canvas是否有内容: {has_content}")
            
            if not has_content:
                self.log_message("⚠️ Canvas似乎为空，等待内容加载...")
                self.safe_sleep(2)  # 等待验证码加载
            
            # 方法1: 使用JavaScript获取canvas内容
            try:
                canvas_data = self.driver.execute_script("""
                    var canvas = arguments[0];
                    var ctx = canvas.getContext('2d');
                    return canvas.toDataURL('image/png').substring(22);
                """, canvas_element)
                self.log_message("✅ 方法1: 成功提取canvas图像数据")
                
                # 将base64数据转换为图像
                import base64
                image_data = base64.b64decode(canvas_data)
                image = Image.open(io.BytesIO(image_data))
                self.log_message(f"✅ 提取的图像尺寸: {image.size[0]}x{image.size[1]}")
                
                # 保存原始图像用于调试
                image.save("debug_canvas_original.png")
                self.log_message("💾 保存原始canvas图像: debug_canvas_original.png")
                
            except Exception as e:
                self.log_message(f"❌ 方法1失败: {e}")
                # 方法2: 截图canvas区域
                self.log_message("🔄 尝试方法2: 截图canvas区域...")
                screenshot = self.driver.get_screenshot_as_png()
                full_image = Image.open(io.BytesIO(screenshot))
                
                location = canvas_element.location
                size = canvas_element.size
                self.log_message(f"✅ Canvas位置: ({location['x']}, {location['y']}) 大小: {size['width']}x{size['height']}")
                
                # 裁剪canvas区域
                left = location['x']
                top = location['y']
                right = left + size['width']
                bottom = top + size['height']
                
                image = full_image.crop((left, top, right, bottom))
                image.save("debug_canvas_crop.png")
                self.log_message("💾 保存裁剪的canvas图像: debug_canvas_crop.png")
            
            # 保存原始图像
            image.save("debug_canvas_original.png")
            self.log_message("💾 保存原始图像: debug_canvas_original.png")
            
            # 图像预处理以提高OCR准确率
            processed_image = self.preprocess_captcha_image(image)
            processed_image.save("debug_canvas_processed.png")
            self.log_message("💾 保存预处理后图像: debug_canvas_processed.png")
            
            # 转换为numpy数组供easyOCR使用
            captcha_array = np.array(processed_image)
            
            # 使用easyOCR识别英语验证码，优化参数设置
            self.log_message("🔍 开始英语验证码OCR识别...")
            
            # 英语字母数字字符集 (针对验证码常用字符)
            allowlist = '0123456789abcdefghijklmnopqrstuvwxyz'
            
            # 方法1: 标准参数，适用于清晰的验证码
            results = reader.readtext(
                captcha_array, 
                detail=0,           # 只返回文字内容，不返回位置信息
                paragraph=False,    # 不合并段落
                width_ths=0.7,      # 文字宽度阈值
                height_ths=0.7,     # 文字高度阈值
                allowlist=allowlist, # 限制字符范围
                decoder='greedy',    # 贪婪解码器，速度快
                beamWidth=5,        # 束搜索宽度
                batch_size=1        # 批处理大小
            )
            self.log_message(f"📊 标准OCR结果: {results}")
            
            # 方法2: 如果结果不理想，尝试更宽松的参数
            if not results or len(''.join(results).strip()) < 3:
                self.log_message("🔄 尝试宽松参数...")
                results2 = reader.readtext(
                    captcha_array,
                    detail=0,
                    paragraph=False,
                    width_ths=0.4,      # 降低宽度阈值
                    height_ths=0.4,     # 降低高度阈值
                    allowlist=allowlist,
                    decoder='beamsearch', # 使用更精确的束搜索解码器
                    beamWidth=10        # 增加束宽度
                )
                self.log_message(f"📊 宽松参数结果: {results2}")
                if results2 and len(''.join(results2).strip()) > len(''.join(results).strip()):
                    results = results2
                    self.log_message("✅ 使用宽松参数结果")
            
            # 方法3: 如果还是不行，尝试最宽松的设置
            if not results or len(''.join(results).strip()) < 3:
                self.log_message("🔄 尝试最宽松设置...")
                results3 = reader.readtext(
                    captcha_array,
                    detail=0,
                    paragraph=False,
                    width_ths=0.2,      # 最低宽度阈值
                    height_ths=0.2,     # 最低高度阈值
                    allowlist=allowlist,
                    decoder='beamsearch',
                    beamWidth=20,       # 最大束宽度
                    batch_size=1
                )
                self.log_message(f"📊 最宽松设置结果: {results3}")
                if results3 and len(''.join(results3).strip()) > len(''.join(results).strip()):
                    results = results3
                    self.log_message("✅ 使用最宽松设置结果")
            
            if results:
                # 获取最可能的结果，保持原始大小写
                raw_text = ''.join(results).strip()
                self.log_message(f"📝 合并后文本: '{raw_text}'")
                
                # 移除空格和特殊字符，但保持字母的大小写
                captcha_text = raw_text.replace(' ', '').replace('-', '').replace('_', '')
                self.log_message(f"📝 移除特殊字符后: '{captcha_text}'")
                
                # 只保留字母和数字，转换为小写
                captcha_text = ''.join(c for c in captcha_text if c.isalnum())
                self.log_message(f"📝 过滤后验证码 (原始): '{captcha_text}' (长度: {len(captcha_text)})")
                
                # 转换为小写（网站要求）
                captcha_text = captcha_text.lower()
                self.log_message(f"📝 转换为小写: '{captcha_text}'")
                
                if len(captcha_text) >= 3:  # 降低最小长度要求
                    self.log_message(f"🎯 Canvas验证码识别成功: {captcha_text}")
                    return captcha_text
                else:
                    self.log_message(f"⚠️ 识别结果太短 (长度:{len(captcha_text)})，无法使用")
                    return None
            else:
                self.log_message(f"❌ Canvas验证码识别失败")
                return None
                
        except Exception as e:
            self.log_message(f"❌ Canvas验证码识别出错: {e}")
            import traceback
            self.log_message(f"🔍 详细错误信息: {traceback.format_exc()}")
            return None
            
    def recognize_captcha_fallback(self, element):
        """备用验证码识别方法，针对img元素"""
        try:
            self.log_message("🔍 开始备用验证码识别 (img元素)...")
            # 初始化easyOCR，专门配置英语识别
            reader = easyocr.Reader(
                lang_list=['en'],  # 仅使用英语模型
                gpu=False,         # 不使用GPU，提高稳定性
                verbose=False,     # 不显示详细日志
                download_enabled=True  # 如果需要会自动下载模型
            )
            self.log_message("✅ 备用easyOCR初始化完成 (英语模型)")
            
            # 截取验证码元素的截图
            screenshot = self.driver.get_screenshot_as_png()
            image = Image.open(io.BytesIO(screenshot))
            self.log_message("✅ 获取页面截图")
            
            # 获取验证码元素的位置和大小
            location = element.location
            size = element.size
            self.log_message(f"✅ 验证码位置: ({location['x']}, {location['y']}) 大小: {size['width']}x{size['height']}")
            
            # 裁剪验证码区域
            left = location['x']
            top = location['y']
            right = left + size['width']
            bottom = top + size['height']
            
            captcha_image = image.crop((left, top, right, bottom))
            self.log_message("✅ 裁剪验证码区域")
            
            # 保存裁剪的图像用于调试
            captcha_image.save("debug_fallback_captcha.png")
            self.log_message("💾 保存备用识别图像: debug_fallback_captcha.png")
            
            # 转换为numpy数组供easyOCR使用（保持原始图像）
            captcha_array = np.array(captcha_image)
            
            # 识别英语验证码文字
            self.log_message("🔍 开始备用英语OCR识别...")
            allowlist = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
            results = reader.readtext(
                captcha_array, 
                detail=0, 
                paragraph=False,
                width_ths=0.6,      # 适中的宽度阈值
                height_ths=0.6,     # 适中的高度阈值
                allowlist=allowlist,
                decoder='beamsearch', # 使用精确解码器
                beamWidth=10,       # 适中的束宽度
                batch_size=1
            )
            self.log_message(f"📊 备用OCR结果: {results}")
            
            if results:
                raw_text = ''.join(results).strip()
                self.log_message(f"📝 备用合并后文本: '{raw_text}'")
                
                captcha_text = raw_text.replace(' ', '')
                self.log_message(f"📝 备用移除空格后: '{captcha_text}'")
                
                captcha_text = ''.join(c for c in captcha_text if c.isalnum())
                self.log_message(f"📝 备用过滤后验证码 (原始): '{captcha_text}'")
                
                # 转换为小写（网站要求）
                captcha_text = captcha_text.lower()
                self.log_message(f"📝 备用转换为小写: '{captcha_text}'")
                
                if len(captcha_text) >= 3:  # 降低最小长度要求
                    self.log_message(f"🎯 备用验证码识别成功: {captcha_text}")
                    return captcha_text
                else:
                    self.log_message(f"⚠️ 备用识别结果太短 (长度:{len(captcha_text)})，无法使用")
                    return None
            else:
                self.log_message(f"❌ 备用验证码识别失败")
                return None
                
        except Exception as e:
            self.log_message(f"❌ 备用验证码识别出错: {e}")
            return None
            
    def start_automation(self):
        self.start_button.config(state=tk.DISABLED)
        self.pause_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.NORMAL)
        self.is_paused = False
        
        # 在新线程中运行自动化
        self.automation_thread = threading.Thread(target=self.run_automation)
        self.automation_thread.daemon = True
        self.automation_thread.start()
        
    def pause_automation(self):
        try:
            if not self.is_paused:
                self.is_paused = True
                if self.is_window_active():
                    self.pause_button.config(text="继续")
                self.log_message("⏸️ 程序已暂停")
            else:
                self.is_paused = False
                if self.is_window_active():
                    self.pause_button.config(text="暂停")
                self.log_message("▶️ 程序继续运行")
        except tk.TclError:
            self.log_message("❌ 无法更新暂停按钮状态，但操作已执行")
        
    def stop_automation(self):
        if self.driver:
            try:
                self.driver.quit()
                self.log_message("🛑 自动化已停止")
            except:
                pass
        
        # 安全地更新按钮状态
        try:
            if self.is_window_active():
                self.start_button.config(state=tk.NORMAL)
                self.pause_button.config(state=tk.DISABLED, text="暂停")
                self.stop_button.config(state=tk.DISABLED)
                self.is_paused = False
        except tk.TclError:
            pass  # GUI已销毁，忽略按钮状态更新

    def check_pause(self):
        """检查暂停状态，如果暂停则等待继续"""
        while self.is_paused:
            time.sleep(0.1)
            
    def safe_sleep(self, seconds):
        """支持暂停的睡眠函数"""
        remaining_time = float(seconds)  # 确保是浮点数
        
        while remaining_time > 0:
            if self.is_paused:
                self.check_pause()  # 等待恢复，但不重置时间
                continue
            
            # 每次最多sleep 0.1秒，以便及时响应暂停
            sleep_time = min(0.1, remaining_time)
            time.sleep(sleep_time)
            remaining_time -= sleep_time
    # === 放在 class AutoRobotGUI: 内部 ===

    def check_login_by_token_step(self, key="uspomena", min_len=80, tries=12, interval=0.25):
        """
        仅基于当前窗口的 Local/SessionStorage 检查登录是否成功。
        """
        self.log_message("🔍 基于 LocalStorage 检查登录结果…")
        try:
            # 如需调试可打印 origin
            # origin = self.driver.execute_script("return window.location.origin;")
            # self.log_message(f"🌐 当前 origin: {origin}")

            token = None
            for _ in range(tries):
                token = self.driver.execute_script("""
                    const k = arguments[0];
                    let v = null;
                    try { v = (window.localStorage && localStorage.getItem(k)) || null; } catch(e) {}
                    if (!v) { try { v = (window.sessionStorage && sessionStorage.getItem(k)) || null; } catch(e) {} }
                    return v;
                """, key)

                if token and len(token) >= min_len:
                    self.login_token = token
                    return True

                self.safe_sleep(interval)

            return False

        except Exception as e:
            self.log_message(f"⚠️ 检查登录过程异常：{e}")
            return False


    def check_login_with_log_step(self):
        ok = self.check_login_by_token_step()
        if ok:
            tok_len = len(getattr(self, "login_token", "") or "")
            self.log_message(f"✅ 获取token 成功（长度 {tok_len}）")
        else:
            self.log_message("❌ 获取token 失败")
        return ok

    def close_error_popup_step(self, timeout=6):
        """
        关闭登录失败后的弹窗（SweetAlert 的 OK 按钮）。
        返回 True 表示尝试过并基本关闭成功；False 表示没找到可关闭的弹窗。
        """
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC

        self.log_message("🧹 尝试关闭错误弹窗…")

        # 1) 先尝试是否为原生 alert（有些站点会用浏览器 alert）
        try:
            alert = self.driver.switch_to.alert
            txt = alert.text
            alert.accept()
            self.log_message(f"✅ 已关闭原生 Alert：{txt[:80]}")
            return True
        except Exception:
            pass

        # 2) SweetAlert v1 常见选择器
        btn_sel = "button.swal-button.swal-button--confirm"
        overlay_sel = ".swal-overlay, .swal2-container, .swal-modal"

        # 等待 OK 按钮出现
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, btn_sel))
            )
        except Exception:
            self.log_message("ℹ️ 未发现 SweetAlert OK 按钮")
            return False

        # 点击 OK（优先正常点击，失败再 JS 兜底）
        try:
            # 先滚动到按钮居中
            try:
                el = self.driver.find_element(By.CSS_SELECTOR, btn_sel)
                self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
            except Exception:
                pass

            if hasattr(self, "safe_click"):
                self.safe_click(btn_sel, timeout=timeout, hide_overlays=False)
            else:
                WebDriverWait(self.driver, timeout).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, btn_sel))
                ).click()
            self.log_message("✅ 已点击 SweetAlert 的 OK 按钮")
        except Exception as e:
            # JS 兜底
            try:
                clicked = self.driver.execute_script("""
                    const sel = arguments[0];
                    const b = document.querySelector(sel);
                    if (!b) return false;
                    b.click();
                    b.dispatchEvent(new MouseEvent('click', {bubbles:true, cancelable:true}));
                    return true;
                """, btn_sel)
                if clicked:
                    self.log_message("✅ 使用 JS 兜底关闭弹窗")
                else:
                    self.log_message(f"❌ 关闭弹窗失败：{e}")
                    return False
            except Exception as ee:
                self.log_message(f"❌ 关闭弹窗异常：{ee}")
                return False

        # 3) 等待遮罩层消失（提高稳定性）
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located((By.CSS_SELECTOR, overlay_sel))
            )
        except Exception:
            # 兜底按 ESC（部分配置支持）
            try:
                from selenium.webdriver.common.keys import Keys
                self.driver.switch_to.active_element.send_keys(Keys.ESCAPE)
            except Exception:
                pass

        return True

          

    def run_automation(self):
        try:
            # === 1. 读取账号配置 ===
            if not self.execute_step("read_config", self.update_delays):
                return
            self.log_message("🚀 开始自动化流程...")
            
            # === 2. 启动浏览器并访问网站 ===
            def start_browser_step():
                options = webdriver.ChromeOptions()
                options.add_argument("--start-maximized")
                self.driver = webdriver.Chrome(options=options)
                
                website_url = self.selectors.get("website_url", "https://e-meterai.co.id/")
                self.driver.get(website_url)
                self.log_message(f"📱 已访问网站: {website_url}")
                self.safe_sleep(self.delays["page_load"])
                return True
            
            if not self.execute_step("start_browser", start_browser_step):
                return

            # === 3. 关闭首页弹窗 ===
            def close_popup_step():
                try:
                    popup_selector = self.selectors.get("popup_close", ".close")
                    if popup_selector.startswith("."):
                        WebDriverWait(self.driver, self.delays["popup_close"]).until(
                            EC.element_to_be_clickable((By.CLASS_NAME, popup_selector[1:]))).click()
                    else:
                        WebDriverWait(self.driver, self.delays["popup_close"]).until(
                            EC.element_to_be_clickable((By.CSS_SELECTOR, popup_selector))).click()
                    self.log_message("✅ 已关闭首页弹窗")
                    return True
                except:
                    self.log_message("ℹ️ 未发现首页弹窗或已关闭")
                    return True
            
            self.execute_step("close_popup", close_popup_step)

            # === 4. 进入登录页 ===
            def enter_login_step():
                try:
                    login_btn_selector = self.selectors.get("login_button", ".rn-button-style--2")
                    if login_btn_selector.startswith("."):
                        self.driver.find_element(By.CLASS_NAME, login_btn_selector[1:]).click()
                    else:
                        self.driver.find_element(By.CSS_SELECTOR, login_btn_selector).click()
                    self.log_message("✅ 已点击 BELI E-METERAI 按钮")
                    return True
                except Exception as e:
                    self.log_message(f"❌ 无法点击登录入口: {e}")
                    return False
            
            if not self.execute_step("enter_login", enter_login_step):
                return

            # === 5. 登录账号 ===
            def login_account_step():
                username_selector = self.selectors.get("username_input", "#user")
                password_selector = self.selectors.get("password_input", "#password")
                
                WebDriverWait(self.driver, self.delays["file_upload"]).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, username_selector)))
                
                self.driver.find_element(By.CSS_SELECTOR, username_selector).send_keys(self.account_var.get())
                self.driver.find_element(By.CSS_SELECTOR, password_selector).send_keys(self.password_var.get())
                self.log_message("✅ 已输入账号密码")
                return True
            
            if not self.execute_step("login_account", login_account_step):
                return

            # 处理验证码（作为登录步骤的一部分）
            self.log_message("🔐 开始处理验证码...")
            try:
                captcha_selector = self.selectors.get("captcha_input", "#user_captcha_input")
                captcha_element = self.driver.find_element(By.CSS_SELECTOR, captcha_selector)
                self.log_message("✅ 找到验证码输入框")
                
                # 详细检查输入框属性
                element_info = {
                    "tag_name": captcha_element.tag_name,
                    "class": captcha_element.get_attribute("class"),
                    "placeholder": captcha_element.get_attribute("placeholder"),
                    "type": captcha_element.get_attribute("type"),
                    "id": captcha_element.get_attribute("id"),
                    "enabled": captcha_element.is_enabled(),
                    "displayed": captcha_element.is_displayed(),
                    "current_value": captcha_element.get_attribute("value"),
                    "readonly": captcha_element.get_attribute("readonly"),
                    "disabled": captcha_element.get_attribute("disabled")
                }
                
                self.log_message("📋 验证码输入框详细信息:")
                for key, value in element_info.items():
                    self.log_message(f"   {key}: {value}")
                
                # 滚动到元素位置确保可见
                self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", captcha_element)
                self.safe_sleep(1)
                self.log_message("📄 已滚动到验证码输入框位置")
                
                # 尝试移除可能的readonly或disabled属性
                self.driver.execute_script("""
                    arguments[0].removeAttribute('readonly');
                    arguments[0].removeAttribute('disabled');
                    arguments[0].style.pointerEvents = 'auto';
                """, captcha_element)
                self.log_message("🔧 已尝试移除readonly/disabled属性")
                
            except Exception as e:
                self.log_message(f"❌ 无法找到验证码输入框: {e}")
                self.driver.save_screenshot("captcha_element_error.png")
                return
            
            # 首先尝试自动识别（如果启用）
            captcha_success = False
            if self.auto_captcha_var.get():
                self.log_message("🤖 启用自动识别模式")
                try:
                    # 优先尝试识别canvas验证码
                    captcha_code = self.recognize_captcha_canvas()
                    if captcha_code:
                        captcha_element.send_keys(captcha_code)
                        self.log_message(f"✅ 已自动输入验证码: {captcha_code}")
                        captcha_success = True
                    else:
                        # 如果canvas识别失败，尝试备用方法
                        self.log_message("⚠️ Canvas识别失败，尝试备用方法...")
                        try:
                            captcha_img = self.driver.find_element(By.CSS_SELECTOR, "img[src*='captcha']")
                            self.log_message("✅ 找到img验证码元素")
                            captcha_code = self.recognize_captcha_fallback(captcha_img)
                            if captcha_code:
                                captcha_element.send_keys(captcha_code)
                                self.log_message(f"✅ 已使用备用方法输入验证码: {captcha_code}")
                                captcha_success = True
                        except Exception as fallback_error:
                            self.log_message(f"⚠️ 备用方法也失败: {fallback_error}")
                except Exception as e:
                    self.log_message(f"❌ 验证码识别异常: {e}")
                    
                # 如果自动识别失败，提示转为手动输入
                if not captcha_success:
                    self.log_message("⚠️ 自动识别失败，需要手动输入验证码")
            
            # 如果自动识别失败或未启用自动识别，进入手动输入模式
            if not self.auto_captcha_var.get() or not captcha_success:
                self.log_message("👤 启用手动输入模式")
                self.log_message("ℹ️ 程序将等待您输入验证码，请查看浏览器中的验证码图片")
                
                # 只尝试一次获取用户输入
                max_attempts = 3  # 最多尝试3次获取输入，防止GUI问题
                captcha_code = None
                
                for attempt in range(1, max_attempts + 1):
                    # 检查程序是否被暂停或停止
                    self.check_pause()
                    if not self.is_window_active():
                        self.log_message("❌ GUI窗口已关闭，无法继续手动输入")
                        return
                    
                    self.log_message(f"🔄 第{attempt}次尝试获取验证码输入...")
                    captcha_code = self.prompt_for_captcha()
                    
                    if captcha_code:
                        self.log_message(f"✅ 成功获取验证码输入: {captcha_code}")
                        break
                    else:
                        self.log_message(f"⚠️ 第{attempt}次输入获取失败")
                        if attempt < max_attempts:
                            self.safe_sleep(1)
                
                if not captcha_code:
                    self.log_message("❌ 多次尝试后仍无法获取验证码输入，程序将停止")
                    return
                
                # 尝试将验证码填入网页（只尝试一次）
                self.log_message(f"🔐 正在将验证码填入网页: {captcha_code}")
                
                # 尝试不同的输入方法
                methods = [
                    ("标准输入方式", lambda: self._try_standard_input(captcha_element, captcha_code)),
                    ("JavaScript输入方式", lambda: self._try_javascript_input(captcha_element, captcha_code)),
                    ("Actions输入方式", lambda: self._try_actions_input(captcha_element, captcha_code)),
                    ("点击后输入方式", lambda: self._try_click_input(captcha_element, captcha_code))
                ]
                
                input_success = False
                for method_name, method_func in methods:
                    try:
                        self.log_message(f"🔄 尝试{method_name}")
                        if method_func():
                            self.log_message(f"✅ 验证码已通过{method_name}成功填入: {captcha_code}")
                            
                            # 等待一下让页面处理输入事件
                            self.safe_sleep(1)
                            
                            # 再次验证输入框的值是否仍然正确
                            final_value = captcha_element.get_attribute("value")
                            self.log_message(f"🔍 最终验证输入框值: '{final_value}'")
                            
                            if final_value == captcha_code:
                                self.log_message("✅ 验证码确认填入成功，继续执行登录流程...")
                                input_success = True
                                break
                            else:
                                self.log_message(f"⚠️ 验证码值不匹配，期望: {captcha_code}, 实际: {final_value}")
                                continue
                    except Exception as e:
                        self.log_message(f"❌ {method_name}失败: {e}")
                        continue
                
                if not input_success:
                    self.log_message("❌ 验证码填入失败，但程序将继续尝试登录")
                    self.driver.save_screenshot("captcha_input_failed.png")
                    self.log_message("💾 已保存失败截图: captcha_input_failed.png")

            self.safe_sleep(1)

            # 关闭可能的模态框
            try:
                WebDriverWait(self.driver, self.delays["popup_close"]).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, ".modal.show button.close"))).click()
            except:
                pass

            # 点击登录按钮
            if not self.execute_step("submit_login", self.submit_login_in_same_form_step):
                # 点不到按钮时的处理（可重试/关闭弹窗等）
                return False


            # === 6. 检查登录结果并处理验证码错误（失败后点 OK → 点击 .style-login 重新登录；最多3次） ===
            logged_in_ok = False  # ✅ 成功网关：只有 True 才允许继续执行后续步骤

            logged_in_ok = self.check_login_with_log_step()
            self.log_message(f"💾 登录结果如下: {logged_in_ok}")

            if not logged_in_ok:
                self.log_message("🔄 验证码错误，进入自动重试流程")

                max_login_retries = int(self.config.get("captcha_login_max_retries", 3))
                success_after_retry = False

                for retry in range(1, max_login_retries + 1):
                    # 关闭错误弹窗（OK）
                    self.close_error_popup_step(timeout=5)
                    # 然后进入你的重试流程（点击 .style-login、重新输入、再登录…）
                    self.log_message(f"🔁 第 {retry}/{max_login_retries} 次重试…")
                    self.safe_sleep(0.5)

                    # A) 重新打开登录页（点击 .style-login）
                    try:
                        reopen_css = self.selectors.get("reopen_login_button", ".style-login")
                        try:
                            el = self.driver.find_element(By.CSS_SELECTOR, reopen_css)
                            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
                        except Exception:
                            pass
                        if hasattr(self, "safe_click"):
                            self.safe_click(reopen_css, timeout=15, hide_overlays=True)
                        else:
                            WebDriverWait(self.driver, 15).until(
                                EC.element_to_be_clickable((By.CSS_SELECTOR, reopen_css))
                            ).click()
                        self.log_message("✅ 已点击 .style-login，等待登录页出现…")
                    except Exception as e:
                        self.log_message(f"❌ 点击 .style-login 失败：{e}")
                        continue

                    # B) 等待登录表单并重新输入账号/密码
                    try:
                        username_selector = self.selectors.get("username_input", "#user")
                        password_selector = self.selectors.get("password_input", "#password")
                        captcha_selector  = self.selectors.get("captcha_input",  "#user_captcha_input")

                        WebDriverWait(self.driver, 15).until(
                            EC.presence_of_element_located((By.CSS_SELECTOR, username_selector))
                        )
                        u = self.driver.find_element(By.CSS_SELECTOR, username_selector)
                        p = self.driver.find_element(By.CSS_SELECTOR, password_selector)
                        try:
                            u.clear(); p.clear()
                        except Exception:
                            self.driver.execute_script("arguments[0].value=''; arguments[1].value='';", u, p)
                        u.send_keys(self.account_var.get())
                        p.send_keys(self.password_var.get())
                        self.log_message("✅ 已重新填写账号密码")

                        captcha_input = WebDriverWait(self.driver, 10).until(
                            EC.presence_of_element_located((By.CSS_SELECTOR, captcha_selector))
                        )
                        try:
                            captcha_input.clear()
                        except Exception:
                            self.driver.execute_script("arguments[0].value='';", captcha_input)
                    except Exception as e:
                        self.log_message(f"❌ 登录表单未就绪：{e}")
                        continue

                    # C) 刷新验证码并自动识别（与首次一致；不做手动补偿）
                    try:
                        refresh_css = self.selectors.get("captcha_refresh_button", None)
                        if refresh_css:
                            self.safe_click(refresh_css, timeout=5, hide_overlays=True)
                        else:
                            cap_canvas_css = self.selectors.get("captcha_canvas", "#canv")
                            self.driver.execute_script(
                                "const c=document.querySelector(arguments[0]); if(c) c.click();",
                                cap_canvas_css
                            )
                        self.safe_sleep(0.4)

                        code = self.recognize_captcha_canvas()
                        if not code:
                            self.log_message("✖️ 本轮未识别到验证码，进入下一轮…")
                            continue

                        filled = (
                            (hasattr(self, "_try_standard_input")  and self._try_standard_input(captcha_input, code)) or
                            (hasattr(self, "_try_javascript_input") and self._try_javascript_input(captcha_input, code)) or
                            (hasattr(self, "_try_actions_input")   and self._try_actions_input(captcha_input, code)) or
                            (hasattr(self, "_try_click_input")     and self._try_click_input(captcha_input, code))
                        )
                        if not filled:
                            self.driver.execute_script("arguments[0].value = arguments[1];", captcha_input, code)
                        self.log_message(f"✅ 已自动输入验证码: {code}")
                        self.safe_sleep(0.6)
                    except Exception as e:
                        self.log_message(f"❌ 识别/填入验证码异常：{e}")
                        continue

                    # D) 再次点击【Log In】提交
                    submit_selector = self.selectors.get(
                        "submit_login", "//button[@type='submit' and contains(text(), 'Log In')]"
                    )
                    try:
                        login_button = WebDriverWait(self.driver, self.delays.get("login_wait", 10)).until(  # [FIX] 使用 .get 防止 KeyError
                            EC.element_to_be_clickable((By.XPATH, submit_selector))
                        )
                        login_button.click()
                    except Exception:
                        # JS 兜底点击
                        self.driver.execute_script("""
                            const xp = arguments[0];
                            const el = document.evaluate(xp, document, null,
                                XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;
                            if (el) el.click();
                        """, submit_selector)
                    self.log_message("✅ 已重试点击登录，等待结果…")
                    self.safe_sleep(2)

                    # E) 判定：优先按 token 判断；失败再看是否有错误弹窗；最后做一次“延迟写入”补读
                    try:
                        # 1) 基于 token 的快速判断（会打印 成功/失败 日志）
                        if self.check_login_with_log_step():  # [FIX] 以 token 为准
                            self.log_message("✅ 重试后登录成功（基于 token）")
                            success_after_retry = True
                            break

                        # 2) 若失败，尝试检测并关闭 OK 弹窗（有弹窗则视为失败，继续下一轮）
                        if self.close_error_popup_step(timeout=2):  # [FIX] 统一用关闭弹窗方法
                            self.log_message("✖️ 本轮重试仍失败（出现 OK 弹窗），准备下一轮…")
                            self.safe_sleep(0.5)
                            continue

                        # 3) 再给站点一点时间写 token，最后一次补读
                        self.safe_sleep(0.8)
                        if self.check_login_by_token_step():  # [FIX] 延迟补读
                            self.log_message("✅ 重试后登录成功（延迟写入补读命中）")
                            success_after_retry = True
                            break

                        self.log_message("⚠️ 本轮未成功，继续下一轮…")  # [FIX] 明确记录失败
                    except Exception as _:
                        self.log_message("⚠️ 判定阶段异常，继续下一轮…")  # [FIX] 异常不视为成功

                    # [FIX] ❌ 删除原先这里的“无条件成功三连”：
                    # self.log_message("✅ 重试后登录成功")
                    # success_after_retry = True
                    # break

                if not success_after_retry:
                    self.log_message(f"❌ 登录重试次数已达上限（{max_login_retries} 次），停止流程")
                    return False  # [FIX] 明确返回 False（否则外层收到 None）
                else:
                    logged_in_ok = True  # ✅ 成功：允许继续
            else:
                # 首次就成功
                logged_in_ok = True


            # —— 只有登录成功时，才进入第 7 步等后续流程 —— 
            if not logged_in_ok:
                return


            
            # === 7. 登录后关闭弹窗 ===
            def close_login_popup_step():
                self.log_message("🔄 登录完成，正在关闭登录后弹窗...")
                self.safe_sleep(self.delays["after_login"])
                popup_closed = 0
                
                modal_selector = self.selectors.get("modal_close", "button.close")
                for selector in [modal_selector, ".modal.show button.close"]:
                    try:
                        WebDriverWait(self.driver, 2).until(
                            EC.element_to_be_clickable((By.CSS_SELECTOR, selector))).click()
                        popup_closed += 1
                        self.log_message(f"✅ 关闭了弹窗: {selector}")
                    except:
                        pass
                
                if popup_closed == 0:
                    self.log_message("ℹ️ 没有发现需要关闭的弹窗")
                return True
        
            # 只有登录成功时才执行
            if logged_in_ok:
                self.execute_step("close_login_popup", close_login_popup_step)
                
            # === 7. 遍历并处理所有 PDF 文件 ===
            def process_files_step():
                self.log_message("📂 开始搜索PDF文件...")
                pdf_files = [f for f in os.listdir() if f.lower().endswith(".pdf")]
                pdf_files.sort(key=lambda f: os.path.getmtime(f))

                self.log_message(f"📄 发现 {len(pdf_files)} 个PDF文件待处理")
                if len(pdf_files) == 0:
                    self.log_message("⚠️ 当前目录没有PDF文件，程序将结束")
                    return True

                self.log_message("🚀 开始自动处理PDF文件...")
                return self.process_pdf_files(pdf_files)


            self.log_message(f"🧪 login_success={logged_in_ok}")

            # 一行网关：未登录直接 return；登录成功才执行第7步
            if not logged_in_ok or not self.execute_step("process_files", process_files_step):
                return


            self.log_message("🎉 所有文件处理完成！")


        except Exception as e:
            self.log_message(f"❌ 主流程发生异常：{str(e)}")
            traceback.print_exc()
            if self.driver:
                self.driver.save_screenshot("screenshot_error.png")

        finally:
            # 安全地更新按钮状态
            try:
                if self.is_window_active():
                    self.start_button.config(state=tk.NORMAL)
                    self.pause_button.config(state=tk.DISABLED, text="暂停")
                    self.stop_button.config(state=tk.DISABLED)
                    self.is_paused = False
            except tk.TclError:
                pass  # GUI已销毁，忽略按钮状态更新
            
            if self.driver:
                self.log_message("🚪 程序已结束，浏览器窗口将保持开启")
            
    def process_pdf_files(self, pdf_files):
        """处理PDF文件列表"""
        for index, filename in enumerate(pdf_files, 1):
            try:
                self.check_pause()  # 检查是否暂停
                self.log_message(f"📄 正在处理第 {index} 个文件: {filename}")

                if not self.execute_step("click_pembubuhan", self._click_pembubuhan):
                    continue

                # 上传 PDF
                def upload_pdf_step():
                    file_input_selector = self.selectors.get("file_input", "input[type='file']")
                    WebDriverWait(self.driver, self.delays["file_upload"]).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, file_input_selector))).send_keys(
                        os.path.abspath(filename))
                    return True
                
                if not self.execute_step("upload_pdf", upload_pdf_step):
                    continue

                # 输入日期
                def input_date_step():
                    tanggal_value = datetime.now().strftime("%Y-%m-%d")
                    date_selector = self.selectors.get("date_input", "#tgldoc")
                    if date_selector.startswith("#"):
                        element_id = date_selector[1:]
                        self.driver.execute_script(f"document.getElementById('{element_id}').value = arguments[0];", tanggal_value)
                    else:
                        element = self.driver.find_element(By.CSS_SELECTOR, date_selector)
                        element.clear()
                        element.send_keys(tanggal_value)
                    return True
                
                if not self.execute_step("input_date", input_date_step):
                    continue

                # 输入文档编号
                def input_doc_number_step():
                    doc_number_selector = self.selectors.get("doc_number_input", "input[placeholder*='nomor dokumen']")
                    dokumen_input = self.driver.find_element(By.CSS_SELECTOR, doc_number_selector)
                    dokumen_input.clear()
                    dokumen_input.send_keys(filename)
                    return True
                
                if not self.execute_step("input_doc_number", input_doc_number_step):
                    continue

                # 选择文档类型
                def select_doc_type_step():
                    dropdown_selector = self.selectors.get("doc_type_dropdown", "div.css-yk16xz-control")
                    option_selector = self.selectors.get("doc_type_option", "//div[contains(text(), 'Dokumen Transaksi')]")
                    
                    WebDriverWait(self.driver, self.delays["file_upload"]).until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, dropdown_selector))).click()
                    WebDriverWait(self.driver, self.delays["file_upload"]).until(
                        EC.element_to_be_clickable((By.XPATH, option_selector))).click()
                    return True
                
                if not self.execute_step("select_doc_type", select_doc_type_step):
                    continue

                # 点击最后一页
                def click_last_page_step():
                    last_selector = self.selectors.get("last_button", "//button[@class='btn' and normalize-space(text())='Last']")
                    last_button = WebDriverWait(self.driver, self.delays["file_upload"]).until(
                        EC.element_to_be_clickable((By.XPATH, last_selector))
                    )
                    last_button.click()
                    self.log_message("✅ 已点击最后一页")
                    return True
                
                if not self.execute_step("click_last_page", click_last_page_step):
                    continue

                # 移动印章
                if not self.execute_step("move_stamp_on_current_last_page", self.move_stamp_on_current_last_page_step):
                    continue

                
                # 点击贴印章
                def click_bubuhkan_step():
                    bubuhkan_selector = self.selectors.get("bubuhkan_button", "//button[contains(text(), 'Bubuhkan e-Meterai')]")
                    confirm_selector = self.selectors.get("confirm_yes_button", "//button[contains(text(), 'Ya')]")
                    
                    WebDriverWait(self.driver, self.delays["file_upload"]).until(
                        EC.element_to_be_clickable((By.XPATH, bubuhkan_selector))).click()
                    WebDriverWait(self.driver, self.delays["payment_confirm"]).until(
                        EC.element_to_be_clickable((By.XPATH, confirm_selector))).click()
                    return True
                
                if not self.execute_step("click_bubuhkan", click_bubuhkan_step):
                    continue

                # 输入 PIN
                def input_pin_step():
                    pin_code = self.pin_var.get()
                    pin_selector = self.selectors.get("pin_inputs", "input.pincode-input-text")
                    pin_inputs = WebDriverWait(self.driver, self.delays["file_upload"]).until(
                        EC.presence_of_all_elements_located((By.CSS_SELECTOR, pin_selector)))
                    
                    for i, digit in enumerate(pin_code):
                        pin_inputs[i].clear()
                        pin_inputs[i].send_keys(digit)
                        self.safe_sleep(self.delays["pin_input"])
                    return True
                
                if not self.execute_step("input_pin", input_pin_step):
                    continue

                # 确认 PIN
                def confirm_pin_step():
                    continue_selector = self.selectors.get("continue_button", "//button[text()='Lanjutkan']")
                    WebDriverWait(self.driver, self.delays["file_upload"]).until(
                        EC.element_to_be_clickable((By.XPATH, continue_selector))).click()
                    return True
                
                if not self.execute_step("confirm_pin", confirm_pin_step):
                    continue

                # 下载已贴花文件
                def download_file_step():
                    download_selector = self.selectors.get("download_button", "//button[contains(text(), 'UNDUH')]")
                    WebDriverWait(self.driver, self.delays["download_wait"]).until(
                        EC.element_to_be_clickable((By.XPATH, download_selector))).click()
                    self.log_message(f"✅ 已下载完成: {filename}")
                    self.safe_sleep(self.delays["between_files"])
                    return True
                
                if not self.execute_step("download_file", download_file_step):
                    continue

                # 关闭提示弹窗
                def close_tips_popup_step():
                    try:
                        close_selector = self.selectors.get("modal_close", "button.close")
                        WebDriverWait(self.driver, self.delays["popup_close"]).until(
                            EC.element_to_be_clickable((By.CSS_SELECTOR, close_selector))).click()
                    except:
                        pass
                    return True
                
                self.execute_step("close_tips_popup", close_tips_popup_step)

            except Exception as file_err:
                self.log_message(f"⚠️ 文件处理失败: {filename}，错误：{file_err}")
                self.driver.save_screenshot(f"error_{filename.replace('.pdf', '')}.png")
                continue

        self.log_message("🎉 所有文件处理完成！")
        return True
            
    def prompt_for_captcha(self):
        """使用更稳定的自定义对话框获取验证码输入"""
        try:
            if not self.is_window_active():
                self.log_message("❌ GUI窗口不可用")
                return None
            
            # 创建自定义对话框
            dialog = tk.Toplevel(self.root)
            dialog.title("验证码输入")
            dialog.geometry("300x120")
            dialog.resizable(False, False)
            dialog.transient(self.root)
            dialog.grab_set()
            
            # 居中显示
            dialog.update_idletasks()
            x = (dialog.winfo_screenwidth() // 2) - (300 // 2)
            y = (dialog.winfo_screenheight() // 2) - (120 // 2)
            dialog.geometry(f"300x120+{x}+{y}")
            
            # 输入框变量
            result = tk.StringVar()
            user_clicked_ok = tk.BooleanVar(value=False)
            
            # 创建界面
            tk.Label(dialog, text="请输入验证码 (小写字母+数字):").pack(pady=10)
            entry = tk.Entry(dialog, textvariable=result, width=20)
            entry.pack(pady=5)
            entry.focus()
            
            # 按钮框架
            button_frame = tk.Frame(dialog)
            button_frame.pack(pady=10)
            
            def on_ok():
                user_clicked_ok.set(True)
                dialog.destroy()
            
            def on_cancel():
                result.set("")
                dialog.destroy()
            
            def on_enter(event):
                on_ok()
            
            tk.Button(button_frame, text="确定", command=on_ok, width=8).pack(side=tk.LEFT, padx=5)
            tk.Button(button_frame, text="取消", command=on_cancel, width=8).pack(side=tk.LEFT, padx=5)
            
            # 绑定回车键
            entry.bind("<Return>", on_enter)
            
            # 等待用户操作
            dialog.wait_window()
            
            # 获取结果
            if user_clicked_ok.get():
                captcha_text = result.get().strip()
                if captcha_text:
                    final_result = captcha_text.lower()
                    self.log_message(f"📝 用户输入验证码: '{final_result}'")
                    return final_result
                else:
                    self.log_message("⚠️ 输入为空")
                    return None
            else:
                self.log_message("⚠️ 用户取消了验证码输入")
                return None
                
        except Exception as e:
            self.log_message(f"❌ 验证码输入异常: {e}")
            return None
        


def resource_path(filename):
    """
    返回 exe 所在目录的路径，供外部文件读取（如 config.properties）
    """
    if getattr(sys, 'frozen', False):
        # 如果是 PyInstaller 打包后的 exe
        base_path = os.path.dirname(sys.executable)
    else:
        # 如果是普通 Python 运行
        base_path = os.path.dirname(__file__)

    return os.path.join(base_path, filename)


def main():
    root = tk.Tk()
    app = AutoRobotGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
