//
//  FontAttributes+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".FontAttributes+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface FontAttributes (CoreDataProperties)

+ (NSFetchRequest<FontAttributes *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, retain) NSObject *color;
@property (nullable, nonatomic, retain) NSObject *stroke;
@property (nonatomic) int32_t strokeWidth;

@end

NS_ASSUME_NONNULL_END
