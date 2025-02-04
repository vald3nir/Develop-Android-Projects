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
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}

rootProject.name = "Projects Android"

// Toolkit Libs
include(":toolkit:networking")
include(":toolkit:helpers")
include(":toolkit:compose")
include(":toolkit:services")
include(":toolkit:firebase")
include(":toolkit:autentication")

// Smart Energy Project
//include(":smartenergy:solargeneration:app")
//include(":smartenergy:solargeneration:features:home")
//include(":smartenergy:solargeneration:features:boot")
//include(":smartenergy:commons:database")
//include(":smartenergy:commons:service")
//include(":smartenergy:commons:coredomain")
//include(":smartenergy:commons:designsystem")

//include(":appMyCandidate")
include(":projects:AppShoppingList:app")
include(":projects:appMyExams")
//include(":examples:demoDatabase")
//include(":examples:demoCompose")


