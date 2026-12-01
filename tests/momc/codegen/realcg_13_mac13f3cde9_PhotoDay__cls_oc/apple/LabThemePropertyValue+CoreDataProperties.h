//
//  LabThemePropertyValue+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "PhotoDayShared.LabThemePropertyValue+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface LabThemePropertyValue (CoreDataProperties)

+ (NSFetchRequest<LabThemePropertyValue *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *exId;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *labThemePropertyId;
@property (nonatomic) int32_t position;
@property (nullable, nonatomic, copy) NSString *value;
@property (nullable, nonatomic, retain) LabThemeProperty *labThemeProperty;

@end

NS_ASSUME_NONNULL_END
