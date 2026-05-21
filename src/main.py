"""Main application entry point with custom window"""
import sys
import logging
from pathlib import Path

# Setup paths
SRC_DIR = Path(__file__).parent
ROOT_DIR = SRC_DIR.parent.parent
sys.path.insert(0, str(ROOT_DIR))

# Import configuration and logger
from src.core.logger import setup_logger
from src.core.config import config

# Setup logger
logger = setup_logger("Her2Nue", logging.INFO)

def main():
    """Main application entry point"""
    try:
        logger.info("="*60)
        logger.info("Her2Nue IHC Cancer Prediction ML Application")
        logger.info(f"Version: {config.get('APPLICATION.version', '1.0.0')}")
        logger.info("Starting application with custom window...")
        logger.info("="*60)
        
        # Import PyQt6 application
        from PyQt6.QtWidgets import QApplication
        from src.ui.screens.splash import SplashScreen
        from src.ui.widgets import CustomMainWindow
        from src.ui.theme import theme
        
        # Create application
        app = QApplication(sys.argv)
        
        # Configure application
        app.setApplicationName(config.get('APPLICATION.name', 'Her2Nue'))
        app.setApplicationVersion(config.get('APPLICATION.version', '1.0.0'))
        app.setStyle('Fusion')
        
        # Apply global stylesheet
        app.setStyleSheet(theme.get_stylesheet())
        
        # Start with splash screen
        splash = SplashScreen()
        
        def on_splash_finished():
            """After splash, show main window"""
            logger.info("Splash screen completed, showing main window")
            
            # Create main window with custom title bar
            main_window = CustomMainWindow("Her2Nue - IHC Cancer Prediction System")
            
            # Load login screen
            from src.ui.screens.splash import LoginScreen
            login_screen = LoginScreen()
            main_window.set_content(login_screen)
            
            main_window.show()
        
        splash.splash_finished.connect(on_splash_finished)
        splash.show()
        
        sys.exit(app.exec())
    
    except Exception as e:
        logger.error(f"Application failed to start: {e}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    main()
