package com.vald3nir.myexams.di

import android.content.Context
import androidx.compose.ui.graphics.Color
import com.vald3nir.toolkit.compose.designSystem.preference.ThemePreferences
import com.vald3nir.toolkit.compose.designSystem.schema.AppColorScheme
import com.vald3nir.toolkit.compose.designSystem.schema.ScreenColorSchema
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.android.qualifiers.ApplicationContext
import dagger.hilt.components.SingletonComponent
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
object ThemeModule {

    @Provides
    @Singleton
    fun provideThemePreferences(@ApplicationContext context: Context): ThemePreferences {
        return ThemePreferences(context)
    }

    @Provides
    @Singleton
    fun provideAppColorScheme(@ApplicationContext context: Context, themePreferences: ThemePreferences): AppColorScheme {
        val colors = appMyExamsTheme()
        return AppColorScheme(lightColorScheme = colors, darkColorScheme = colors, isDarkMode = themePreferences.isDarkMode(context))
    }
}


internal fun appMyExamsTheme() = ScreenColorSchema(
    // Colors for main screens
    backgroundColor = Color.White,
    textColor = Color.Black,
    linkColor = Color.Blue,
    iconTint = Color.Blue,

    // Colors for buttons
    buttonBackgroundColor = Color.Blue,
    buttonTextColor = Color.White,

    // Colors for toolbars
    toolbarBackgroundColor = Color(0xFFF6EEEE),
    toolbarTextColor = Color.Black,
    toolbarIconTint = Color.Black,

    // Colors for boxes, menus or highlighted components
    highlightedBackgroundColor = Color.Blue,
    highlightedTextColor = Color.White,
    highlightedIconTint = Color.White,

    // Colors for item in a list
    itemListBackgroundColor = Color.White,
    itemListTextColor = Color.Black,
    itemListIconTint = Color.Black,

    // Colors for checkbox components
    checkedColor = Color(0xFF2E2EE8),
    checkmarkColor = Color.White,
    uncheckedColor = Color(0xFF2E2EE8),
    disabledColor = Color.Gray,

    // Colors for Dialogs
    dialogBackgroundColor = Color.White,
    dialogTextColor = Color.Black,
    dialogConfirmBtnTextColor = Color.White,
    dialogConfirmBtnBackgroundColor = Color.Blue,
    dialogCancelBtnTextColor = Color.Black,
    dialogCancelBtnBackgroundColor = Color.White,

    // Colors for BottomSheet
    bottomSheetBackgroundColor = Color.LightGray,
    bottomSheetTextColor = Color.Black,
    bottomSheetIconTint = Color.Black,

    // Colors for Switch
    switchEnableColor = Color.Blue,
    switchDisableColor = Color.Gray,
)
