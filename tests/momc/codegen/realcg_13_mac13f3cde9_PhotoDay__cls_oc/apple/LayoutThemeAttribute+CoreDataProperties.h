//
//  LayoutThemeAttribute+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".LayoutThemeAttribute+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface LayoutThemeAttribute (CoreDataProperties)

+ (NSFetchRequest<LayoutThemeAttribute *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *labThemePropertyId;
@property (nullable, nonatomic, copy) NSString *layoutThemeId;
@property (nullable, nonatomic, copy) NSString *propCode;
@property (nullable, nonatomic, copy) NSString *themePropertyValueId;
@property (nullable, nonatomic, copy) NSString *title;
@property (nullable, nonatomic, copy) NSString *value;
@property (nullable, nonatomic, retain) NSSet<LayoutTheme *> *associatedLayoutThemeList;

@end

@interface LayoutThemeAttribute (CoreDataGeneratedAccessors)

- (void)addAssociatedLayoutThemeListObject:(LayoutTheme *)value;
- (void)removeAssociatedLayoutThemeListObject:(LayoutTheme *)value;
- (void)addAssociatedLayoutThemeList:(NSSet<LayoutTheme *> *)values;
- (void)removeAssociatedLayoutThemeList:(NSSet<LayoutTheme *> *)values;

@end

NS_ASSUME_NONNULL_END
