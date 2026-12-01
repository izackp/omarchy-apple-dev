//
//  Pet+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Pet+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Pet (CoreDataProperties)

+ (NSFetchRequest<Pet *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, retain) Kid *owner;

@end

NS_ASSUME_NONNULL_END
