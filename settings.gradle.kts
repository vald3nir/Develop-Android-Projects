pluginManagement {
    includeBuild("toolkit/build-logic")
    repositories {
        google {
            content {
                includeGroupByRegex("com\\.android.*")
                includeGroupByRegex("com\\.google.*")
                includeGroupByRegex("androidx.*")
            }
        }
        mavenCentral()
        gradlePluginPortal()
        maven { url = uri("https://www.jitpack.io") }
    }
}

dependencyResolutionManagement {
    repositoriesMode = RepositoriesMode.FAIL_ON_PROJECT_REPOS
    repositories {
        google {
            content {
                includeGroupByRegex("com\\.android.*")
                includeGroupByRegex("com\\.google.*")
                includeGroupByRegex("androidx.*")
            }
        }
        mavenCentral()
    }
}

check(JavaVersion.current().isCompatibleWith(JavaVersion.VERSION_17)) {
    """
    Now in Android requires JDK 17+ but it is currently using JDK ${JavaVersion.current()}.
    Java Home: [${System.getProperty("java.home")}]
    https://developer.android.com/build/jdks#jdk-config-in-studio
    """.trimIndent()
}

rootProject.name = "Projects Android"

// Develop Projects
include(":projects:appTemplate:app")
include(":projects:appSmartHouse:app")
include(":projects:appShoppingList:app")
include(":projects:appMyExams:app")
//include(":projects:appEixoFinanceiro:app")
include(":projects:appControleVeicular:app")

// Toolkit Libs
include(":toolkit:core")
include(":toolkit:designsystem")
include(":toolkit:libs:auth")
include(":toolkit:libs:servicelocation")
include(":toolkit:libs:camera")